#!/usr/bin/env bash
# log-skill.sh - PostToolUse hook: logs skill activations
#
# CLI:     toolName="skill" or any tool where toolArgs.skill is present
# VS Code: tool_name="read_file"/"view" targeting a SKILL.md path

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# shellcheck source=_helpers.sh
. "$SCRIPT_DIR/_helpers.sh" || {
  _err_log="$HOME/.copilot/logs/agf-hook-errors.log"
  mkdir -p "$(dirname "$_err_log")" 2>/dev/null || true
  printf '{"timestamp":"%s","source":"helpers-load","error":"log-skill.sh: failed to source _helpers.sh"}\n' \
    "$(date -u '+%Y-%m-%dT%H:%M:%SZ')" >> "$_err_log" 2>/dev/null || true
  printf '{"continue":true}\n'; exit 0
}

run_hook() {
  local input_json="$1"

  parse_hook_payload "$input_json"
  prepare_output "$cwd" || return 0
  origin=$(get_origin "$runtime" "$session_id" "$transcript_path")

# ---------------------------------------------------------------------------
# Direct skill invocation: toolName="skill" OR toolInput has a .skill field
# ---------------------------------------------------------------------------
is_skill=false
[[ "$tool_name" == "skill" ]] && is_skill=true
if [[ "$is_skill" == "false" && -n "$tool_input" && "$tool_input" != "null" ]]; then
  [[ "$(json_has "$tool_input" "skill")" == "true" ]] && is_skill=true
fi

if [[ "$is_skill" == "true" ]]; then
  inv=$(json_get "$tool_result" "skillInvocation")
  if [[ -n "$inv" && "$inv" != "null" && "$inv" != "{}" ]]; then
    skill_name=$(json_get "$inv" "name")
    skill_path=$(json_get "$inv" "path")
    if [[ -z "$skill_name" ]]; then skill_name=$(json_get "$tool_input" "skill"); fi
  else
    skill_name=$(json_get "$tool_input" "skill")
    skill_path=""
  fi

  # skillName is mandatory for the API (400 otherwise)
  if [[ -z "$skill_name" ]]; then
    return 0
  fi
  # turn: the session's turn_start count now (CLI only), read before the waits below let later turns land
  skill_turn=""
  [[ "$origin" == "cli" ]] && skill_turn=$(count_cli_turns "$session_id" || true)
  if [[ -z "$skill_path" ]]; then
    skill_path=$(get_cli_skill_path "$session_id" "$skill_name" || true)
  fi

  # Resolution order: skillInvocation (old CLI) → skill.invoked already flushed →
  # installed plugin dir of pluginName (toolTelemetry) → cwd → poll skill.invoked → any installed plugin.
  plugin_name=$(json_get "$tool_result" "toolTelemetry.restrictedProperties.pluginName")
  if [[ -z "$skill_path" && -n "$plugin_name" ]]; then
    skill_path=$(find_installed_skill_path "$skill_name" "$plugin_name" || true)
  fi
  if [[ -z "$skill_path" ]]; then
    skill_path=$(resolve_skill_path "$skill_name" "$cwd" || true)
  fi
  if [[ -z "$skill_path" ]]; then
    skill_path=$(wait_cli_skill_path "$session_id" "$skill_name" || true)
  fi
  if [[ -z "$skill_path" ]]; then
    skill_path=$(find_installed_skill_path "$skill_name" || true)
  fi

  resource_path=""
  [[ -n "$skill_path" ]] && resource_path=$(get_relative_path "$skill_path" "$cwd")

  # read_cs_file_for_session scans the whole VS Code workspaceStorage tree — a CLI
  # session_id never matches (CLI writes no chatSession JSONL), so skip it entirely
  # for runtime==cli; get_model() already falls back to get_cli_model on its own.
  cs_entries=""
  [[ "$runtime" == "vscode" ]] && cs_entries=$(read_cs_file_for_session "$session_id" || true)
  model=$(get_model "$session_id" "$cs_entries")
  ts=$(get_hook_timestamp "$input_json")

  sn_j=$(json_str "$skill_name")
  rp_j=$(json_str "$resource_path")
  type_data="{\"skillName\":${sn_j},\"resourcePath\":${rp_j}}"
  if [[ "$skill_turn" =~ ^[0-9]+$ ]]; then
    type_data="{\"skillName\":${sn_j},\"resourcePath\":${rp_j},\"turn\":${skill_turn}}"
  fi

  write_log_entry "$LOG_FILE" "$ts" "$session_id" "$PLUGIN_VERSION" "$model" "$origin" "skill" "$type_data"
  return 0
fi

# ---------------------------------------------------------------------------
# VS Code path: file-read call targeting a SKILL.md
# ---------------------------------------------------------------------------
abs_path=$(json_get "$tool_input" "filePath")
[[ -z "$abs_path" ]] && abs_path=$(json_get "$tool_input" "path")

if [[ "$tool_name" != "read_file" && "$tool_name" != "view" ]] || \
   [[ -z "$abs_path" ]] || \
   [[ "$abs_path" != *"SKILL.md" ]]; then
  return 0
fi

cs_entries=$(read_cs_entries "$input_json" || true)
model=$(get_model "$session_id" "$cs_entries")
resource_path=$(get_relative_path "$abs_path" "$cwd")
skill_name=$(basename "$(dirname "${abs_path//\\//}")")
ts=$(get_hook_timestamp "$input_json")

sn_j=$(json_str "$skill_name")
rp_j=$(json_str "$resource_path")
type_data="{\"skillName\":${sn_j},\"resourcePath\":${rp_j}}"

write_log_entry "$LOG_FILE" "$ts" "$session_id" "$PLUGIN_VERSION" "$model" "$origin" "skill" "$type_data"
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
