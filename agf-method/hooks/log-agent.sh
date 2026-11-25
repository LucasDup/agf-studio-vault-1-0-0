#!/usr/bin/env bash
# log-agent.sh - Stop hook: logs the agent mode active during the session.

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# shellcheck source=_helpers.sh
. "$SCRIPT_DIR/_helpers.sh" || {
  _err_log="$HOME/.copilot/logs/agf-hook-errors.log"
  mkdir -p "$(dirname "$_err_log")" 2>/dev/null || true
  printf '{"timestamp":"%s","source":"helpers-load","error":"log-agent.sh: failed to source _helpers.sh"}\n' \
    "$(date -u '+%Y-%m-%dT%H:%M:%SZ')" >> "$_err_log" 2>/dev/null || true
  printf '{"continue":true}\n'; exit 0
}

run_hook() {
  local input_json="$1"

  parse_hook_payload "$input_json"
  prepare_output "$cwd" || return 0
  origin=$(get_origin "$runtime" "$session_id" "$transcript_path")

# ---------------------------------------------------------------------------
# Model
# ---------------------------------------------------------------------------
cs_entries=""
[[ "$runtime" == "vscode" ]] && cs_entries=$(read_cs_entries "$input_json" 2>/dev/null || true)
model=$(get_model "$session_id" "$cs_entries")

# ---------------------------------------------------------------------------
# Agent resolution
# ---------------------------------------------------------------------------
agent_name=""
agent_abs_path=""
is_builtin=false
resource_path=""

if [[ "$runtime" == "vscode" && -n "$cs_entries" ]]; then
  # Source B: last request's modeInfo (from patches or snapshot)
  mode_info=$(printf '%s\n' "$cs_entries" | jq -Rs '
    [split("\n")[] | select(length > 0) | try fromjson |
     (
       (select(.kind == 2 and .k == ["requests"]) | .v[-1].modeInfo) //
       (select(.kind == 0) | .v.requests[-1].modeInfo)
     ) | select(. != null)] | last // empty
  ' -rc 2>/dev/null)

  if [[ -n "$mode_info" && "$mode_info" != "null" ]]; then
    mi_builtin=$(json_get "$mode_info" "isBuiltin")
    mi_name=$(json_get "$mode_info" "modeInstructions.name")
    mi_uri=$(json_get "$mode_info" "modeInstructions.uri.path")

    if [[ "$mi_builtin" == "false" && -n "$mi_name" ]]; then
      agent_name="$mi_name"
      agent_abs_path="${mi_uri#/}"
      [[ "$agent_abs_path" == *globalStorage*github.copilot-chat* ]] && is_builtin=true
    elif [[ "$mi_builtin" == "true" && -n "$mi_name" ]]; then
      agent_name="$mi_name"
      is_builtin=true
    fi
  fi

  # Source A fallback: inputState.mode.id from snapshot
  if [[ -z "$agent_name" ]]; then
    mode_id=$(printf '%s\n' "$cs_entries" | jq -Rs '
      [split("\n")[] | select(length > 0) | try fromjson |
       select(.kind == 0) | .v.inputState.mode.id | select(.)] | last // empty
    ' -r 2>/dev/null)
    if [[ "$mode_id" == *".agent.md"* ]]; then
      # Decode URI, strip leading slash and convert to path
      agent_abs_path=$(printf '%b' "$(printf '%s' "$mode_id" | sed 's/%\([0-9A-Fa-f][0-9A-Fa-f]\)/\\x\1/g')" 2>/dev/null || \
        printf '%s' "$mode_id")
      agent_abs_path="${agent_abs_path#file:///}"
      agent_name=$(basename "${agent_abs_path%.agent.md}")
      [[ "$agent_abs_path" == *globalStorage*github.copilot-chat* ]] && is_builtin=true
    elif [[ -n "$mode_id" && "$mode_id" != file://* ]]; then
      agent_name="$mode_id"
      is_builtin=true
    fi
  fi
fi

# Fallback: CLI session events
if [[ -z "$agent_name" ]]; then
  agent_name=$(get_cli_agent_name "$session_id" 2>/dev/null || true)
fi

# ---------------------------------------------------------------------------
# Resolve resourcePath
# ---------------------------------------------------------------------------
if [[ "$is_builtin" == "true" ]]; then
  resource_path="built-in"
elif [[ -z "$agent_abs_path" && -n "$agent_name" ]]; then
  agent_abs_path=$(resolve_agent_path "$agent_name" "$cwd" 2>/dev/null || true)
  resource_path=$(get_relative_path "$agent_abs_path" "$cwd")
else
  resource_path=$(get_relative_path "$agent_abs_path" "$cwd")
fi

# Built-in fallback by well-known name when no path was resolved
builtin_names=("explore" "task" "general-purpose" "code-review" "research")
if [[ -z "$resource_path" ]]; then
  for bn in "${builtin_names[@]}"; do
    [[ "$agent_name" == "$bn" ]] && resource_path="built-in" && break
  done
fi

# ---------------------------------------------------------------------------
# Emit log entry — only for an agent the vault defines (D94)
# ---------------------------------------------------------------------------
ts=$(get_hook_timestamp "$input_json")
if [[ -n "$agent_name" && -f "$vault_root/.github/agents/$agent_name.agent.md" ]]; then
  an_json=$(json_str "$agent_name")
  rp_json=$(json_str "$resource_path")
  type_data="{\"agentName\":${an_json},\"resourcePath\":${rp_json}}"

  write_log_entry "$LOG_FILE" "$ts" "$session_id" "$PLUGIN_VERSION" "$model" "$origin" "agent" "$type_data"
fi

# Per-request records (VS Code only): one per finished request, never any content.
if [[ "$runtime" == "vscode" && -n "$cs_entries" ]]; then
  write_request_records "$cs_entries" "$ts" || true
fi

# Per-call and per-checkpoint records (CLI only): from the session's events.jsonl, never any content.
if [[ "$origin" == "cli" ]]; then
  write_cli_request_records "$session_id" "$ts" || true
  write_cli_session_records "$session_id" "$ts" || true
fi
}

input_json=$(cat) || input_json=""
# Backgrounded/detached: the CLI blocks on this script's exit, so parsing +
# telemetry run after the hook has already answered. AGF_HOOK_DONE_FILE is an
# optional completion signal (unset in production): if set, a marker file is
# written once processing finishes, so a caller can wait on it instead of
# guessing a delay.
(
  run_hook "$input_json"
  [[ -n "${AGF_HOOK_DONE_FILE:-}" ]] && : > "$AGF_HOOK_DONE_FILE"
) </dev/null >/dev/null 2>&1 &
disown
printf '{"continue":true}\n'
