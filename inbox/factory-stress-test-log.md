# Factory stress test log: agf-studio through Temporal and the factory

Append-only; one line per event; written when it happens, with its evidence path; never edited, corrected by a later line that cites the earlier one.
Format: `- <ISO timestamp UTC> · <phase/step> · <command or workflow id> · <outcome> · <vault commit or run folder> · [+|-|?] <observation>`
`[+]` worked, `[-]` went wrong, `[?]` open question. Names only, never a secret value.
The procedure is in `inbox/factory-stress-test-runbook.md` (sections 4 and 5); the log is committed once, at the end of the session (runbook 3.12).

