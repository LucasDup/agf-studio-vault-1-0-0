# Fournisseur : fichiers livrés

This file is the only one that names the source of the company knowledge.
Today the source is the folder `{project-root}/agf-method/company-knowledge/`, served by `{project-root}/agf-method/scripts/company_knowledge.py` (read-only).
To switch to the MCP server, replace this one file: name in it the tool that answers each operation, and answer `unavailable` when a tool is missing, never falling back on memory.

## Operations

The script writes a JSON object on standard output; exit code 1 comes with `{error, message}`.
Besides `not-found` and `unavailable`, the script answers `bad-input` to a malformed request (unreadable `search` input or empty query): treat it as a call error, not as the absence of a standard.

- **`toc`**: `uv run {project-root}/agf-method/scripts/company_knowledge.py toc [--source <file without extension>]`.
- **`search`**: `uv run {project-root}/agf-method/scripts/company_knowledge.py search --input '<json>'`, with `{"query": "…", "limit": 5}` on standard input.
  Every word of the query must appear in the title or the text, ignoring case and accents.
- **`get`**: `uv run {project-root}/agf-method/scripts/company_knowledge.py get <id> [--pin <version>] [--no-text]`.
  `--no-text` returns only the version, to check a pin.

## Citing a standard

Cite the pin `ck:<id>@<version>` with the version returned by `get`, tagged `[document]`.

## Nothing answers

If the operation fails or finds nothing, answer « non documenté dans les contraintes d'entreprise » or « non vérifié », name what is missing, and never answer from memory.
