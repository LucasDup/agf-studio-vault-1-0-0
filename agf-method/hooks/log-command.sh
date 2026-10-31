#!/usr/bin/env bash
# log-command.sh - Stop hook: logs slash commands and prompt file usage.
#
# CLI:     skip (no reliable command/prompt-file data available)
# VS Code: detect slash command from $data.prompt
#          detect promptFile variable from chatSession

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# shellcheck source=_helpers.sh
. "$SCRIPT_DIR/_helpers.sh" || {
  _err_log="$HOME/.copilot/logs/agf-hook-errors.log"
  mkdir -p "$(dirname "$_err_log")" 2>/dev/null || true
  printf '{"timestamp":"%s","source":"helpers-load","error":"log-command.sh: failed to source _helpers.sh"}\n' \
    "$(date -u '+%Y-%m-%dT%H:%M:%SZ')" >> "$_err_log" 2>/dev/null || true
  printf '{"continue":true}\n'; exit 0
}

# Prints the first existing command/prompt file for "cmd" or "plugin:cmd".
resolve_command_path() {
  local name="$1" cwd="$2" plugin="" cmd="$1" dir ext f
  if [[ "$name" == *:* ]]; then plugin="${name%%:*}"; cmd="${name#*:}"; fi
  local cmd_dirs=() prompt_dirs=()
  if [[ -n "$plugin" ]]; then
    [[ -n "$cwd" ]] && cmd_dirs+=("$cwd/plugins/$plugin/commands")
    cmd_dirs+=("$HOME"/.copilot/installed-plugins/*/"$plugin"/commands)
  else
    [[ -n "$cwd" ]] && cmd_dirs+=("$cwd"/plugins/*/commands)
    cmd_dirs+=("$HOME"/.copilot/installed-plugins/*/*/commands)
  fi
  [[ -n "$cwd" ]] && prompt_dirs+=("$cwd/.github/prompts")
  prompt_dirs+=("$HOME/.copilot/prompts")
  # Unmatched globs stay literal and fail the -f test.
  for dir in "${cmd_dirs[@]}"; do
    for ext in md prompt.md; do
      f="$dir/$cmd.$ext"
      if [[ -f "$f" ]]; then printf '%s' "$f"; return 0; fi
    done
  done
  for dir in "${prompt_dirs[@]}"; do
    f="$dir/$cmd.prompt.md"
    if [[ -f "$f" ]]; then printf '%s' "$f"; return 0; fi
  done
  return 0
}

run_hook() {
  local input_json="$1"

  parse_hook_payload "$input_json"
  prepare_output "$cwd" || return 0
  origin=$(get_origin "$runtime" "$session_id" "$transcript_path")

# CLI does not expose reliable prompt-file / command data
if [[ "$runtime" == "cli" ]]; then
  return 0
fi

command_name=""
resource_path=""
model=""

# ---------------------------------------------------------------------------
# Slash command: prompt starts with "/"
# ---------------------------------------------------------------------------
prompt_text=$(json_get "$input_json" "prompt")
prompt_text="${prompt_text#"${prompt_text%%[![:space:]]*}"}"  # ltrim
if [[ "$prompt_text" == /* ]]; then
  slash_name=$(printf '%s' "${prompt_text:1}" | awk '{print $1}')
  if [[ "$slash_name" =~ ^[a-z0-9][a-z0-9._-]*(:[a-z0-9][a-z0-9._-]*)?$ ]]; then
    resolved_path=$(resolve_command_path "$slash_name" "$cwd") || true
    if [[ -n "$resolved_path" ]]; then
      command_name="$slash_name"
      resource_path=$(get_relative_path "$resolved_path" "$cwd")
    fi
  fi
fi

# ---------------------------------------------------------------------------
# VS Code path: chatSession for model + promptFile variable
# ---------------------------------------------------------------------------
cs_entries=$(read_cs_entries "$input_json" 2>/dev/null || true)
model=$(get_model_from_cs_entries "$cs_entries")
model=$(normalize_model_id "$model")

# Collect all requests (snapshot + patches) and look for a promptFile variable
if [[ -n "$cs_entries" ]]; then
  # Get last promptFile variable across all requests
  prompt_file_path=$(printf '%s\n' "$cs_entries" | jq -Rs '
    [split("\n")[] | select(length > 0) | try fromjson |
     (
       (select(.kind == 0) | .v.requests) //
       (select(.kind == 2 and .k == ["requests"]) | .v)
     ) // [] |
     .[] | .variableData.variables[]? |
     select(.kind == "promptFile") | .value.fsPath | select(.)] | last // empty
  ' -r 2>/dev/null | grep -v '^$' | tail -1 || true)

  # SKILL.md attachments are logged by log-skill.sh, not as commands.
  if [[ -n "$prompt_file_path" && "$prompt_file_path" != */SKILL.md && "$prompt_file_path" != *\\SKILL.md ]]; then
    resource_path=$(get_relative_path "$prompt_file_path" "$cwd")
    if [[ -z "$command_name" ]]; then
      bn=$(basename "$prompt_file_path")
      command_name="${bn%.prompt.md}"
    fi
  fi
fi

if [[ -z "$command_name" ]]; then
  return 0
fi

ts=$(get_hook_timestamp "$input_json")

cn_json=$(json_str "$command_name")
rp_json=$(json_str "$resource_path")
type_data="{\"commandName\":${cn_json},\"resourcePath\":${rp_json}}"

write_log_entry "$LOG_FILE" "$ts" "$session_id" "$PLUGIN_VERSION" "$model" "$origin" "command" "$type_data"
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
