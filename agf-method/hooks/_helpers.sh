#!/usr/bin/env bash
# _helpers.sh - Shared utilities for hook scripts (bash equivalent of _helpers.ps1)
# Source this file: . "$(dirname "${BASH_SOURCE[0]}")/_helpers.sh"

# ---------------------------------------------------------------------------
# Output toggles
# ---------------------------------------------------------------------------
# File today (the vault's usage log); the company telemetry API later, with no change of format.
AGF_LOG_FILE_ENABLED="${AGF_LOG_FILE_ENABLED:-true}"
AGF_LOG_API_ENABLED="${AGF_LOG_API_ENABLED:-false}"
AGF_LOG_URL_DEFAULT="${AGF_LOG_URL_DEFAULT:-}"
AGF_ERROR_LOG="${AGF_ERROR_LOG:-$HOME/.copilot/logs/agf-hook-errors.log}"

# Write a JSONL error entry to agf-hook-errors.log.
# Covers: auth failures, API errors, file-write errors, helpers-load errors.
# Never gated by AGF_LOG_FILE_ENABLED — error logging is always active.
write_hook_error() {
  local source="$1" error_msg="$2" detail="${3:-}"
  local ts; ts=$(date -u '+%Y-%m-%dT%H:%M:%SZ')
  local line
  line=$(jq -cn \
    --arg ts "$ts" --arg src "$source" --arg err "$error_msg" --arg det "$detail" \
    'if $det != "" then {timestamp:$ts,source:$src,error:$err,detail:$det}
     else {timestamp:$ts,source:$src,error:$err} end' 2>/dev/null) || return
  [[ -z "$line" ]] && return
  mkdir -p "$(dirname "$AGF_ERROR_LOG")" 2>/dev/null || true
  printf '%s\n' "$line" >> "$AGF_ERROR_LOG" 2>/dev/null || true
}

# ---------------------------------------------------------------------------
# JSON utilities — requires jq (no python3 needed)
# ---------------------------------------------------------------------------

if ! command -v jq >/dev/null 2>&1; then
  # A hook never breaks a session: record nothing, answer continue, exit 0.
  printf 'agf-hooks: jq is required but not found. Install: brew install jq / apt install jq / scoop install jq\n' >&2
  printf '{"continue":true}\n'
  exit 0
fi

# json_get <json> <dot.path>  — returns plain value or empty string
# Strings are returned unquoted; objects/arrays as compact JSON.
json_get() {
  [[ -z "$1" || "$1" == "null" ]] && return
  local path="${2:-}"
  local jq_expr
  if [[ -z "$path" ]]; then
    jq_expr=". | select(. != null)"
  else
    jq_expr="try (.${path}) | select(. != null)"
  fi
  printf '%s' "$1" | jq -rc "$jq_expr" 2>/dev/null
}

# json_has <json> <key>  — prints true or false
json_has() {
  [[ -z "$1" || "$1" == "null" ]] && echo "false" && return
  printf '%s' "$1" | jq -r --arg k "$2" \
    'if type == "object" then has($k) | tostring else "false" end' 2>/dev/null || echo "false"
}

# json_str <value>  — JSON-encodes a string (quoted); empty input returns null
json_str() {
  [[ -z "$1" ]] && printf 'null' && return
  jq -n --arg v "$1" '$v' 2>/dev/null || printf 'null'
}

# ---------------------------------------------------------------------------
# Field normalisation across runtimes (camelCase CLI vs snake_case VS Code)
# ---------------------------------------------------------------------------
get_session_id() {
  local v; v=$(json_get "$1" "session_id"); [[ -n "$v" ]] && printf '%s' "$v" && return
  json_get "$1" "sessionId"
}

get_tool_name() {
  local v; v=$(json_get "$1" "toolName"); [[ -n "$v" ]] && printf '%s' "$v" && return
  json_get "$1" "tool_name"
}

# Returns compact JSON object or "null"
get_tool_input() {
  local has_ta; has_ta=$(json_has "$1" "toolArgs")
  if [[ "$has_ta" == "true" ]]; then json_get "$1" "toolArgs"
  else json_get "$1" "tool_input"
  fi
}

get_tool_result() {
  local has_tr; has_tr=$(json_has "$1" "toolResult")
  if [[ "$has_tr" == "true" ]]; then json_get "$1" "toolResult"
  else json_get "$1" "tool_result"
  fi
}

get_tool_result_type() {
  local tr; tr=$(get_tool_result "$1")
  [[ -z "$tr" || "$tr" == "null" ]] && return
  local v; v=$(json_get "$tr" "resultType"); [[ -n "$v" ]] && printf '%s' "$v" && return
  json_get "$tr" "result_type"
}

get_tool_result_text() {
  local tr; tr=$(get_tool_result "$1")
  if [[ -z "$tr" || "$tr" == "null" ]]; then
    json_get "$1" "tool_response"
    return
  fi
  local v; v=$(json_get "$tr" "textResultForLlm"); [[ -n "$v" ]] && printf '%s' "$v" && return
  json_get "$tr" "text_result_for_llm"
}

get_transcript_path() {
  local v; v=$(json_get "$1" "transcript_path"); [[ -n "$v" ]] && printf '%s' "$v" && return
  json_get "$1" "transcriptPath"
}

# ---------------------------------------------------------------------------
# Runtime detection
# ---------------------------------------------------------------------------
get_runtime() {
  local data="$1"
  # CLI camelCase fields
  [[ "$(json_has "$data" "sessionId")"     == "true" ]] && echo "cli"    && return
  [[ "$(json_has "$data" "toolName")"       == "true" ]] && echo "cli"    && return
  [[ "$(json_has "$data" "toolArgs")"       == "true" ]] && echo "cli"    && return
  [[ "$(json_has "$data" "toolResult")"     == "true" ]] && echo "cli"    && return
  [[ "$(json_has "$data" "transcriptPath")" == "true" ]] && echo "cli"    && return
  # VS Code snake_case fields
  [[ "$(json_has "$data" "session_id")"     == "true" ]] && echo "vscode" && return
  [[ "$(json_has "$data" "tool_name")"      == "true" ]] && echo "vscode" && return
  [[ "$(json_has "$data" "tool_input")"     == "true" ]] && echo "vscode" && return
  [[ "$(json_has "$data" "tool_result")"    == "true" ]] && echo "vscode" && return
  [[ "$(json_has "$data" "transcript_path")" == "true" ]] && echo "vscode" && return
  echo "cli"
}

# Single-jq-fork equivalent of get_session_id/get_tool_name/get_tool_input/get_tool_result/
# get_transcript_path/get_runtime + cwd/tool_response combined. Each jq fork costs ~300ms on
# Windows/Git Bash (vs ~a few ms on Linux/macOS), so calling those helpers separately at the top
# of every hook script could alone exceed the 5s hook timeout on Windows. Sets: session_id,
# tool_name, tool_input, tool_result, transcript_path, cwd, runtime, tool_response.
parse_hook_payload() {
  local data="$1"
  local out
  out=$(printf '%s' "$data" | jq -r '
    . as $d
    | ($d.session_id // $d.sessionId // "") as $sid
    | ($d.toolName // $d.tool_name // "") as $tname
    | ($d.toolArgs // $d.tool_input // null) as $ti
    | ($d.toolResult // $d.tool_result // null) as $tr
    | (if $ti == null then "" elif ($ti|type) == "string" then $ti else ($ti|tojson) end) as $tinput
    | (if $tr == null then "" elif ($tr|type) == "string" then $tr else ($tr|tojson) end) as $tresult
    | ($d.transcript_path // $d.transcriptPath // "") as $tpath
    | ($d.cwd // "") as $cwd
    | (if   ($d|has("sessionId")) or ($d|has("toolName")) or ($d|has("toolArgs")) or ($d|has("toolResult")) or ($d|has("transcriptPath")) then "cli"
       elif ($d|has("session_id")) or ($d|has("tool_name")) or ($d|has("tool_input")) or ($d|has("tool_result")) or ($d|has("transcript_path")) then "vscode"
       else "cli" end) as $rt
    | ($d.tool_response // "") as $tresp0
    | (if ($tresp0|type) == "string" then $tresp0 else ($tresp0|tojson) end) as $tresp
    | [$sid, $tname, $tinput, $tresult, $tpath, $cwd, $rt, $tresp] | join("\u001f")
  ' 2>/dev/null)
  # Join with \x1f (Unit Separator) instead of @tsv: @tsv doubles every literal
  # backslash to disambiguate from its own \t/\n escapes, which read -r never
  # undoes — corrupting any Windows path (cwd/transcript_path) or tojson'd
  # tool_input/tool_result containing a quote, silently killing the script
  # under set -e when jq later fails to re-parse the mangled JSON.
  IFS=$'\x1f' read -r session_id tool_name tool_input tool_result transcript_path cwd runtime tool_response <<< "$out"
}

# ---------------------------------------------------------------------------
# Origin: "cli", "chat" or "other" (any other integration, e.g. a foreign transcript path)
# ---------------------------------------------------------------------------
get_origin() {
  local runtime="$1" session_id="$2" transcript_path="${3//\\//}"
  # Level 1: transcript path pattern
  if [[ -n "$transcript_path" ]]; then
    [[ "$transcript_path" == *"/.copilot/session-state/"* ]] && echo "cli"  && return
    [[ "$transcript_path" == *"/GitHub.copilot-chat/transcripts/"* ]] && echo "chat" && return
    echo "other" && return
  fi
  # Level 2: session-state file
  if [[ -n "$session_id" && -n "$HOME" ]]; then
    [[ -f "$HOME/.copilot/session-state/$session_id/events.jsonl" ]] && echo "cli" && return
  fi
  # Level 3: runtime fallback
  [[ "$runtime" == "vscode" ]] && echo "chat" || echo "cli"
}

# ---------------------------------------------------------------------------
# OS family: windows | macos | linux | other (from bash's built-in $OSTYPE, no fork)
# ---------------------------------------------------------------------------
get_os() {
  case "${OSTYPE:-}" in
    msys*|cygwin*|win32*) echo "windows" ;;
    darwin*) echo "macos" ;;
    linux*) echo "linux" ;;
    *) echo "other" ;;
  esac
}

# ---------------------------------------------------------------------------
# Auth token via bpi-cli
# ---------------------------------------------------------------------------
get_bpi_token() {
  local out token
  out=$(bpi-cli connect 2>&1) || return
  token=$(printf '%s\n' "$out" | grep -E '^\S+$' | tail -1)
  [[ -n "$token" ]] && printf '%s' "$token"
}

# Sets coding_client_version for the coding client that started the session,
# whatever the other installs on the machine: CLI -> session.start.copilotVersion (a --resume after an
# upgrade keeps the old version: session.resume carries no copilotVersion); VS Code ->
# session_start.vscodeVersion from the chat debug log next to the transcript. Pure bash (no fork).
get_coding_client_info() {
  local origin="$1" session_id="$2" transcript_path="${3//\\//}"
  local line=""
  coding_client_version=""
  if [[ "$origin" == "cli" ]]; then
    local events="$HOME/.copilot/session-state/$session_id/events.jsonl"
    [[ -n "$session_id" && -f "$events" ]] && { IFS= read -r line < "$events" || true; }
    [[ "$line" =~ \"copilotVersion\":[[:space:]]*\"([^\"]+)\" ]] && coding_client_version="${BASH_REMATCH[1]}"
  elif [[ "$origin" == "chat" ]]; then
    local dbg="${transcript_path%/transcripts/*}/debug-logs/$session_id/main.jsonl"
    [[ -n "$transcript_path" && "$transcript_path" == */transcripts/* && -f "$dbg" ]] && { IFS= read -r line < "$dbg" || true; }
    [[ "$line" =~ \"vscodeVersion\":[[:space:]]*\"([^\"]+)\" ]] && coding_client_version="${BASH_REMATCH[1]}"
  fi
  return 0
}

# ---------------------------------------------------------------------------
# Path helpers
# ---------------------------------------------------------------------------
get_relative_path() {
  local abs_path="$1" cwd="$2"
  abs_path="${abs_path//\\//}"
  cwd="${cwd//\\//}"
  cwd="${cwd%/}"
  local abs_lower cwd_lower
  abs_lower=$(printf '%s' "$abs_path" | tr '[:upper:]' '[:lower:]')
  cwd_lower=$(printf '%s' "$cwd" | tr '[:upper:]' '[:lower:]')
  if [[ "$abs_lower" == "${cwd_lower}/"* ]]; then
    printf '%s' "${abs_path:${#cwd}+1}"
  else
    printf '%s' "$abs_path"
  fi
}

# ---------------------------------------------------------------------------
# Timestamp normalisation
# ---------------------------------------------------------------------------
get_hook_timestamp() {
  local ts
  ts=$(json_get "$1" "timestamp")
  if [[ "$ts" =~ ^[0-9]{10,}$ ]]; then
    local secs=$(( ts / 1000 ))
    local ms; ms=$(printf '%03d' $(( ts % 1000 )))
    # GNU date
    date -u -d "@$secs" "+%Y-%m-%dT%H:%M:%S.${ms}Z" 2>/dev/null && return
    # BSD date (macOS)
    date -u -r "$secs"  "+%Y-%m-%dT%H:%M:%S.${ms}Z" 2>/dev/null && return
  fi
  # The API rejects (400) any timestamp without a timezone: fall back to now.
  if [[ "$ts" =~ ^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}(\.[0-9]+)?(Z|[+-][0-9]{2}:[0-9]{2})$ ]]; then
    printf '%s' "$ts"; return
  fi
  date -u '+%Y-%m-%dT%H:%M:%SZ'
}

normalize_model_id() {
  printf '%s' "${1#copilot/}"
}

# ---------------------------------------------------------------------------
# CLI session events (~/.copilot/session-state/<sessionId>/events.jsonl)
# ---------------------------------------------------------------------------
read_cli_events() {
  local path="$HOME/.copilot/session-state/$1/events.jsonl"
  [[ -f "$path" ]] || return
  cat "$path" 2>/dev/null
}

get_cli_model() {
  local events; events=$(read_cli_events "$1") || true
  [[ -z "$events" ]] && return
  printf '%s\n' "$events" | jq -Rs '
    [split("\n")[] | select(length > 0) | try fromjson] as $evts |
    ([$evts[] | select(.type == "session.model_change")   | .data.newModel    | select(.)] | last) //
    ([$evts[] | select(.type == "session.shutdown")        | .data.currentModel | select(.)] | last) //
    ([$evts[] | select(.type == "tool.execution_complete") | .data.model        | select(.)] | last) //
    ([$evts[] | (.data.currentModel // .data.model)        | select(.)]         | last) //
    empty
  ' -r 2>/dev/null
}

# $2 (skill name) restricts the match to that skill's events; without it, the last event wins.
get_cli_skill_path() {
  local events; events=$(read_cli_events "$1") || true
  [[ -z "$events" ]] && return
  printf '%s\n' "$events" | jq -Rs --arg n "${2:-}" '
    [split("\n")[] | select(length > 0) | try fromjson |
     select(.type == "skill.invoked") |
     select($n == "" or .data.name == $n or
            ((.data.path // "") | gsub("\\\\"; "/") | endswith("/" + $n + "/SKILL.md"))) |
     .data.path | select(.)] | last // empty
  ' -r 2>/dev/null
}

# Current turn of a session: the number of assistant.turn_start events in its events.jsonl, empty when none.
# A skill's "turn" is this count when its hook runs (the skill is invoked in the current turn); same scale as the
# "turn" of the CLI request records. Read before any wait for skill.invoked, which lets later turns land.
count_cli_turns() {
  local events; events=$(read_cli_events "$1") || true
  [[ -z "$events" ]] && return
  printf '%s\n' "$events" | jq -Rs '
    [split("\n")[] | select(length > 0) | try fromjson | select(.type == "assistant.turn_start")] | length | select(. > 0)
  ' -r 2>/dev/null
}

# CLI >= 1.0.8x no longer puts skillInvocation in the postToolUse payload, and writes
# skill.invoked to events.jsonl only AFTER the hook returns. Poll for it (the caller is
# already detached, so waiting is free). Tries: AGF_SKILL_PATH_WAIT_TRIES (default 10), AGF_SKILL_PATH_WAIT_INTERVAL seconds apart (default 0.5).
wait_cli_skill_path() {
  local sid="$1" skill="${2:-}" tries="${AGF_SKILL_PATH_WAIT_TRIES:-10}" p i
  [[ -z "$sid" ]] && return 0
  for ((i = 0; i < tries; i++)); do
    sleep "${AGF_SKILL_PATH_WAIT_INTERVAL:-0.5}"
    p=$(get_cli_skill_path "$sid" "$skill" || true)
    if [[ -n "$p" ]]; then printf '%s' "$p"; return 0; fi
  done
  return 0
}

# Locates <skill>/SKILL.md inside ~/.copilot/installed-plugins/<marketplace|_direct>/<plugin>/skills/.
# With $2 (plugin), only that plugin is searched; without it, the first homonym of any plugin wins.
find_installed_skill_path() {
  local skill="$1" plugin="${2:-*}" root="$HOME/.copilot/installed-plugins" p
  [[ -d "$root" && -n "$skill" ]] || return 0
  for p in "$root"/*/$plugin/skills/"$skill"/SKILL.md; do
    if [[ -f "$p" ]]; then printf '%s' "$p"; return 0; fi
  done
  return 0
}

# Walks events newest→oldest and returns the active agent name.
get_cli_agent_name() {
  local events; events=$(read_cli_events "$1") || true
  [[ -z "$events" ]] && return

  local saw_custom=false saw_conversation=false

  # reverse with tac (Linux) or tail -r (macOS) or awk fallback
  local reversed
  reversed=$(printf '%s\n' "$events" | tac 2>/dev/null \
    || printf '%s\n' "$events" | tail -r 2>/dev/null \
    || printf '%s\n' "$events" | awk '{lines[NR]=$0} END{for(i=NR;i>=1;i--) print lines[i]}')

  while IFS= read -r line; do
    [[ -z "$line" ]] && continue
    local etype; etype=$(json_get "$line" "type")
    case "$etype" in
      subagent.deselected)
        echo "general-purpose"; return ;;
      subagent.selected)
        local name; name=$(json_get "$line" "data.agentName")
        [[ -z "$name" ]] && name=$(json_get "$line" "data.agentDisplayName")
        [[ -n "$name" ]] && printf '%s' "$name" && return ;;
      user.message)
        local content; content=$(json_get "$line" "data.transformedContent")
        [[ "$content" == *"<agent_instructions>"* ]] && saw_custom=true ;;
      assistant.turn_start|assistant.message)
        saw_conversation=true ;;
    esac
  done <<< "$reversed"

  $saw_custom      && echo "custom"          && return
  $saw_conversation && echo "general-purpose" && return
}

# ---------------------------------------------------------------------------
# Path resolution
# ---------------------------------------------------------------------------
resolve_skill_path() {
  local skill_name="$1" cwd="$2"
  [[ -z "$skill_name" || -z "$cwd" ]] && return
  local p="$cwd/.github/skills/$skill_name/SKILL.md"
  [[ -f "$p" ]] && printf '%s' "$p" && return
  local match; match=$(find "$cwd/plugins" -path "*/skills/$skill_name/SKILL.md" 2>/dev/null | head -1)
  [[ -n "$match" ]] && printf '%s' "$match"
}

resolve_agent_path() {
  local agent_name="$1" cwd="$2"
  [[ -z "$agent_name" ]] && return
  local p="$HOME/.copilot/agents/$agent_name.agent.md"
  [[ -f "$p" ]] && printf '%s' "$p" && return
  if [[ -n "$cwd" ]]; then
    p="$cwd/.github/agents/$agent_name.agent.md"
    [[ -f "$p" ]] && printf '%s' "$p" && return
    local match; match=$(find "$cwd/plugins" -path "*/agents/$agent_name.agent.md" 2>/dev/null | head -1)
    [[ -n "$match" ]] && printf '%s' "$match" && return
  fi
}

# ---------------------------------------------------------------------------
# VS Code chatSession helpers
# ---------------------------------------------------------------------------

# Find and read a chatSession JSONL file for a session ID (returns JSONL lines).
read_cs_file_for_session() {
  local session_id="$1"
  local roots=()
  [[ -n "${AGF_VSCODE_STORAGE_ROOT:-}" ]] && roots+=("$AGF_VSCODE_STORAGE_ROOT")
  [[ -n "${XDG_CONFIG_HOME:-}" ]] && roots+=("$XDG_CONFIG_HOME/Code/User/workspaceStorage")
  roots+=("$HOME/.config/Code/User/workspaceStorage")
  roots+=("$HOME/Library/Application Support/Code/User/workspaceStorage")
  [[ -n "${APPDATA:-}" ]] && roots+=("$APPDATA/Code/User/workspaceStorage")
  # Scoop-installed VS Code runs in portable mode: data lives under the app folder itself, not %APPDATA%
  local scoop_root
  for scoop_root in "$HOME"/scoop/apps/vscode/*/data/user-data/User/workspaceStorage; do
    [[ -d "$scoop_root" ]] && roots+=("$scoop_root")
  done

  for root in "${roots[@]}"; do
    [[ -d "$root" ]] || continue
    local path; path=$(find "$root" -name "${session_id}.jsonl" -path "*/chatSessions/*" 2>/dev/null | head -1)
    if [[ -n "$path" && -f "$path" ]]; then
      cat "$path" 2>/dev/null
      return
    fi
  done
}

# Read chatSession from transcript_path derivation, then fall back to storage scan.
read_cs_entries() {
  local data="$1"
  local session_id; session_id=$(get_session_id "$data")
  local transcript_path; transcript_path=$(get_transcript_path "$data")

  if [[ -n "$transcript_path" && -n "$session_id" ]]; then
    # Derive chatSessions path: .../GitHub.copilot-chat/transcripts/<sid>.jsonl
    #                       → .../chatSessions/<sid>.jsonl
    local cs_path
    cs_path=$(printf '%s' "$transcript_path" | sed "s|GitHub\.copilot-chat[/\\\\]transcripts[/\\\\]${session_id}\.jsonl|chatSessions/${session_id}.jsonl|")
    if [[ -f "$cs_path" ]]; then
      cat "$cs_path" 2>/dev/null
      return
    fi
  fi
  read_cs_file_for_session "$session_id"
}

# Extract model identifier from chatSession JSONL lines.
get_model_from_cs_entries() {
  printf '%s\n' "$1" | jq -Rs '
    [split("\n")[] | select(length > 0) | try fromjson |
     select(.kind == 0) | .v.inputState.selectedModel.identifier | select(.)] | last // empty
  ' -r 2>/dev/null
}

# Get model: try CLI events, then VS Code chatSession.
get_model() {
  local session_id="$1" cs_entries="$2"
  local model; model=$(get_cli_model "$session_id")
  if [[ -z "$model" && -n "$cs_entries" ]]; then
    model=$(get_model_from_cs_entries "$cs_entries")
  fi
  [[ -z "$model" ]] && model=$(get_cli_model "$session_id")
  # VS Code writes the chatSession file slightly after the hook fires: retry a few times
  if [[ -z "$model" && "${runtime:-cli}" == "vscode" && -n "$(normalize_session_id "$session_id")" ]]; then
    local i tries="${AGF_CS_RETRY_TRIES:-5}"
    for ((i = 0; i < tries; i++)); do
      sleep "${AGF_CS_RETRY_INTERVAL:-0.2}"
      cs_entries=$(read_cs_file_for_session "$session_id") || true
      if [[ -n "$cs_entries" ]]; then model=$(get_model_from_cs_entries "$cs_entries"); fi
      if [[ -n "$model" ]]; then break; fi
    done
  fi
  normalize_model_id "$model"
}

# Reduce the chatSession patch log ($1, JSONL text) to its final requests, one compact JSON line per
# request, in order: kind 0 sets the snapshot's requests, kind 2 on ["requests"] appends, kind 1 on
# ["requests", i, field] sets a field (last write wins). Only the ids, figures and the model are kept,
# never any content. "done" is true once the request is finished and holds both token counts.
reduce_cs_requests() {
  printf '%s\n' "$1" | jq -Rs -c '
    reduce (split("\n")[] | select(length > 0) | try fromjson) as $p ([];
      if $p.kind == 0 then ($p.v.requests // [])
      elif $p.kind == 2 and $p.k == ["requests"] then . + ($p.v // [])
      elif $p.kind == 1 and ($p.k | type) == "array" and ($p.k | length) == 3 and $p.k[0] == "requests"
           and ($p.k[1] | type) == "number" and $p.k[1] < length then setpath($p.k[1:]; $p.v)
      else . end)
    | .[] | select(type == "object" and (.requestId | type) == "string")
    | {requestId, modelId: (.modelId // null), promptTokens: (.promptTokens // null),
       completionTokens: (.completionTokens // null), copilotCredits: (.copilotCredits // null),
       elapsedMs: (.elapsedMs // null), completedAt: (.modelState.completedAt // null),
       done: (.modelState.value == 1 and (.promptTokens != null) and (.completionTokens != null))}
  ' 2>/dev/null
}

# Write one "request" record per finished request of the chatSession ($1 entries, JSONL text) that the
# day's usage files do not hold yet (dedup by requestId across agf-method/logs/usage/). Needs vault_root,
# LOG_FILE, session_id, PLUGIN_VERSION, origin; $2 is the fallback timestamp.
# VS Code writes the end of the last request slightly after the Stop hook fires: while the last request
# is not finished, retry (AGF_CS_RETRY_TRIES, default 5, AGF_CS_RETRY_INTERVAL seconds apart, default 0.2) before writing what is there.
write_request_records() {
  local entries="$1" fallback_ts="$2" reqs i tries="${AGF_CS_RETRY_TRIES:-5}"
  [[ -z "$entries" ]] && return 0
  reqs=$(reduce_cs_requests "$entries") || true
  for ((i = 0; i < tries; i++)); do
    [[ -z "$reqs" || "$(printf '%s\n' "$reqs" | tail -n 1 | jq -r '.done' 2>/dev/null)" == "true" ]] && break
    sleep "${AGF_CS_RETRY_INTERVAL:-0.2}"
    entries=$(read_cs_entries "$input_json" 2>/dev/null) || true
    reqs=$(reduce_cs_requests "$entries") || true
  done
  [[ -z "$reqs" ]] && return 0

  local known="" f
  while IFS= read -r f; do
    [[ -n "$f" ]] && known+=$'\n'"$(grep -h -o '"requestId":"[^"]*"' "$f" 2>/dev/null || true)"
  done < <(find "$vault_root/agf-method/logs/usage" -name '*.jsonl' 2>/dev/null)

  local line rid ts model data
  while IFS= read -r line; do
    [[ -z "$line" ]] && continue
    [[ "$(printf '%s' "$line" | jq -r '.done' 2>/dev/null)" == "true" ]] || continue
    rid=$(printf '%s' "$line" | jq -r '.requestId')
    [[ "$known" == *"\"requestId\":\"$rid\""* ]] && continue
    ts=$(printf '%s' "$line" | jq -r 'if .completedAt then (.completedAt / 1000 | floor | todate) else "" end' 2>/dev/null)
    [[ -z "$ts" ]] && ts="$fallback_ts"
    model=$(normalize_model_id "$(printf '%s' "$line" | jq -r '.modelId // ""')")
    data=$(printf '%s' "$line" | jq -c '{requestId, modelId, promptTokens, completionTokens, copilotCredits, elapsedMs}')
    write_log_entry "$LOG_FILE" "$ts" "$session_id" "$PLUGIN_VERSION" "$model" "chat" "request" "$data"
    known+=$'\n'"\"requestId\":\"$rid\""
  done <<< "$reqs"
  return 0
}

# Ids already written in the vault's usage files for one key ("requestId" or "checkpointId"), as "key":"id" pairs.
known_usage_ids() {
  local f
  while IFS= read -r f; do
    [[ -n "$f" ]] && { grep -h -o "\"$1\":\"[^\"]*\"" "$f" 2>/dev/null || true; }
  done < <(find "$vault_root/agf-method/logs/usage" -name '*.jsonl' 2>/dev/null)
  return 0
}

# Writes the records that a jq pass over the events emitted as "timestamp<US>model<US>data" lines ($4), as type $3
# for session $1, with fallback timestamp $2. One jq pass decides what is new; only a new record costs more.
write_cli_records() {
  local sid="$1" fallback_ts="$2" type="$3" ts model data
  while IFS=$'\x1f' read -r ts model data; do
    [[ -z "$data" ]] && continue
    [[ -z "$ts" ]] && ts="$fallback_ts"
    write_log_entry "$LOG_FILE" "$ts" "$sid" "$PLUGIN_VERSION" "$(normalize_model_id "$model")" "cli" "$type" "$data"
  done
}

# CLI: one "request" record per session.usage_record of the session's events.jsonl that the usage files do not
# hold yet (dedup by requestId = usage.apiCallId). "turn" counts the assistant.turn_start events before the
# usage record. Ids, counts and model names only. Needs vault_root, LOG_FILE, PLUGIN_VERSION; $2 is the fallback timestamp.
write_cli_request_records() {
  local events; events=$(read_cli_events "$1") || true
  [[ -z "$events" ]] && return 0
  write_cli_records "$1" "$2" request < <(printf '%s\n' "$events" | jq -Rsr --arg known "$(known_usage_ids requestId)" '
    (reduce ($known | split("\n")[]) as $k ({}; .[$k] = true)) as $seen
    | (reduce (split("\n")[] | select(length > 0) | try fromjson) as $e ({turn: 0, out: []};
        if $e.type == "assistant.turn_start" then .turn += 1
        elif $e.type == "session.usage_record" and (($e.data.usage.apiCallId // "") != "") then
          .out += [{timestamp: $e.timestamp, turn: .turn, u: $e.data.usage}]
        else . end)).out
    | to_entries | map(.value + {i: .key} | select($seen["\"requestId\":\"" + .u.apiCallId + "\""] | not))
    | unique_by(.u.apiCallId) | sort_by(.i)
    | .[] | [.timestamp // "", .u.model // "", ({
        requestId: .u.apiCallId, modelId: (.u.model // null), promptTokens: (.u.inputTokens // null),
        completionTokens: (.u.outputTokens // null), cacheReadTokens: (.u.cacheReadTokens // null),
        cacheWriteTokens: (.u.cacheWriteTokens // null), reasoningTokens: (.u.reasoningTokens // null),
        copilotCredits: (.u.cost // null), elapsedMs: (.u.duration // null), turn} | tojson)] | join("\u001f")' 2>/dev/null)
  return 0
}

# CLI: one "session" record per session.usage_checkpoint or session.shutdown event not written yet (dedup by
# the event id, stored as checkpointId): premium requests, AI units (nano AI units / 1e9), tokens, per-agent metrics.
write_cli_session_records() {
  local events; events=$(read_cli_events "$1") || true
  [[ -z "$events" ]] && return 0
  write_cli_records "$1" "$2" session < <(printf '%s\n' "$events" | jq -Rsr --arg known "$(known_usage_ids checkpointId)" '
    (reduce ($known | split("\n")[]) as $k ({}; .[$k] = true)) as $seen
    | [split("\n")[] | select(length > 0) | try fromjson
       | select((.type == "session.usage_checkpoint" or .type == "session.shutdown") and (.id // "") != ""
                and ($seen["\"checkpointId\":\"" + .id + "\""] | not))]
    | unique_by(.id) | .[]
    | . as $e | $e.data as $d | ($d.accountingSnapshot // {}) as $a | ($a.tokenDetails // {}) as $t
    | [$e.timestamp // "", $d.currentModel // "", ({
        checkpointId: $e.id, premiumRequests: ($d.totalPremiumRequests // null),
        aiUnits: (if $d.totalNanoAiu == null then null else ($d.totalNanoAiu / 1e9 * 1000 | round / 1000) end),
        premiumRequestCost: ($a.totalPremiumRequestCost // null), userRequests: ($a.totalUserRequests // null),
        apiDurationMs: ($a.totalApiDurationMs // null),
        tokens: {input: ($t.input.tokenCount // null), cacheRead: ($t.cache_read.tokenCount // null),
                 cacheWrite: ($t.cache_write.tokenCount // null), output: ($t.output.tokenCount // null)},
        agents: [($a.agentMetrics // $d.agentMetrics // {}) | to_entries[]
                 | {name: .key, aiUnits: (if .value.totalNanoAiu == null then null else (.value.totalNanoAiu / 1e9 * 1000 | round / 1000) end),
                    apiDurationMs: (.value.totalApiDurationMs // null)}]} | tojson)] | join("\u001f")' 2>/dev/null)
  return 0
}

# Tool-call ids (toolu_*, call_*) are not session ids: send "", which the API records as "unknown".
normalize_session_id() {
  case "$1" in
    ''|toolu_*|call_*) printf '' ;;
    *) printf '%s' "$1" ;;
  esac
}

# ---------------------------------------------------------------------------
# Vault, author and plugin version
# ---------------------------------------------------------------------------
# The vault root is the nearest folder, from $1 upwards, whose agf-method/ holds manifest.toml.
find_vault_root() {
  local d="${1//\\//}"
  [[ -z "$d" ]] && d="$PWD"
  while [[ -n "$d" ]]; do
    if [[ -f "$d/agf-method/manifest.toml" ]]; then printf '%s' "$d"; return 0; fi
    [[ "$d" == "/" || "$d" != */* ]] && break
    d="${d%/*}"
    [[ -z "$d" ]] && d="/"
  done
  return 0
}

# Same rule as `agf-method logs author`: sha256 of the git email, lowercased and trimmed, 12 characters.
# $1 is the vault root (git is asked there); prints "unknown" when there is no email.
get_author() {
  local email; email=$(git -C "${1:-.}" config user.email 2>/dev/null || true)
  email=$(printf '%s' "$email" | tr '[:upper:]' '[:lower:]')
  email="${email#"${email%%[![:space:]]*}"}"
  email="${email%"${email##*[![:space:]]}"}"
  [[ -z "$email" ]] && { printf 'unknown'; return 0; }
  local h
  if command -v sha256sum >/dev/null 2>&1; then h=$(printf '%s' "$email" | sha256sum)
  else h=$(printf '%s' "$email" | shasum -a 256); fi
  printf '%s' "${h:0:12}"
}

# Package version, read from the vault's manifest.
get_plugin_version() {
  local m="$1/agf-method/manifest.toml" line
  [[ -f "$m" ]] || return 0
  while IFS= read -r line; do
    if [[ "$line" =~ ^version[[:space:]]*=[[:space:]]*\"([^\"]*)\" ]]; then printf '%s' "${BASH_REMATCH[1]}"; return 0; fi
  done < "$m"
  return 0
}

# ---------------------------------------------------------------------------
# Sets vault_root, author, PLUGIN_VERSION and LOG_FILE (agf-method/logs/usage/<date>-<author>.jsonl)
# from the payload's cwd. Returns 1 (and logs the error) when no vault is found.
prepare_output() {
  vault_root=$(find_vault_root "$1")
  if [[ -z "$vault_root" ]]; then
    write_hook_error "vault" "no agf-method/ folder found from ${1:-$PWD}"
    return 1
  fi
  author=$(get_author "$vault_root")
  PLUGIN_VERSION=$(get_plugin_version "$vault_root")
  LOG_FILE="$vault_root/agf-method/logs/usage/$(date -u '+%Y-%m-%d')-$author.jsonl"
}

# ---------------------------------------------------------------------------
# API POST
# ---------------------------------------------------------------------------
send_api_event() {
  local json="$1"
  local url="${AGF_LOG_URL:-$AGF_LOG_URL_DEFAULT}"
  # No default URL (D19): the API on with no URL is a configuration error, checked before bpi-cli and curl.
  if [[ -z "$url" ]]; then
    write_hook_error "config" "AGF_LOG_URL is not set while AGF_LOG_API_ENABLED is true; API call skipped"
    return
  fi
  local token; token=$(get_bpi_token 2>/dev/null) || true
  if [[ -z "$token" ]]; then
    write_hook_error "auth" "bpi-cli returned no token; API call skipped"
    return
  fi
  local response http_code body
  response=$(printf '%s' "$json" | curl -sS -m 2 -X POST "$url" \
    -H 'Content-Type: application/json; charset=utf-8' \
    -H "Authorization: Bearer $token" \
    --data-binary @- \
    -w '\n%{http_code}' 2>&1) || {
    write_hook_error "api" "curl error: $response"
    return
  }
  http_code=$(printf '%s\n' "$response" | tail -n1)
  if [[ "$http_code" != 2[0-9][0-9] ]]; then
    body=$(printf '%s\n' "$response" | sed '$d')
    write_hook_error "api" "HTTP $http_code" "$body"
  fi
}

# ---------------------------------------------------------------------------
# JSONL log writers
# ---------------------------------------------------------------------------
write_log_entry() {
  local log_file="$1" timestamp="$2" session_id="$3" plugin_version="$4" \
        model="$5" origin="$6" type="$7" type_data="${8:-null}"

  local json coding_client_version os
  session_id=$(normalize_session_id "$session_id")
  # transcript_path is the caller's global set by parse_hook_payload
  get_coding_client_info "$origin" "$session_id" "${transcript_path:-}"
  os=$(get_os)
  json=$(jq -cn \
    --arg ts  "$timestamp" \
    --arg sid "$session_id" \
    --arg pv  "$plugin_version" \
    --arg ccv  "$coding_client_version" \
    --arg aut  "${author:-unknown}" \
    --arg os   "$os" \
    --arg mdl "$model" \
    --arg ori "$origin" \
    --arg typ "$type" \
    --argjson td "${type_data:-null}" \
    '{
      timestamp:     $ts,
      sessionId:     $sid,
      pluginVersion: $pv,
      codingClientVersion:     $ccv,
      os:                      $os,
      model:         $mdl,
      origin:        $ori,
      author:        $aut,
      data:          ({"type": $typ} + (if ($td | type) == "object" then $td else {} end))
    }' 2>/dev/null) || return

  if [[ "$AGF_LOG_FILE_ENABLED" == "true" && -n "$json" ]]; then
    mkdir -p "$(dirname "$log_file")" 2>/dev/null || true
    printf '%s\n' "$json" >> "$log_file" 2>/dev/null || write_hook_error "file-write" "Failed to write to $log_file"
  fi
  # if/then/fi, not `[[ ]] && cmd` — under set -e, a false condition as the last statement
  # of a function makes the whole caller exit
  if [[ "$AGF_LOG_API_ENABLED" == "true" && -n "$json" ]]; then
    send_api_event "$json"
  fi
}
