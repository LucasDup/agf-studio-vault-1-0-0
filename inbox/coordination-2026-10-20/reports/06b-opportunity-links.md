# Report 06b · Repoint three opportunities, classify three more

Vault: `~/dev/agentic-factory/sandbox/bmad-ihm-vault`. All six files were found. Nothing committed; only the six opportunity files changed.

## Edits

All twelve replacements applied, each confirmed by grep afterwards.

1. **opp-014** (`capabilities:`): `cap-consultation` → `cap-navigation`. Done.
2. **opp-015** (`capabilities:`): `cap-consultation` → `cap-navigation`. Done.
3. **opp-016** (`capabilities:`): `cap-consultation` → `cap-historique`. Done.
4. **opp-014, opp-015, opp-016** (« Besoin », the « La capability qui porte ce besoin est … `[hypothèse]` » sentence): replaced with `cap-navigation`, `cap-navigation`, `cap-historique`. The tag is kept. Done for all three.
5. **opp-017**: `capabilities: []` → `capabilities:` + `  - cap-historique`; the « Aucune capability existante ne couvre ce besoin : … » sentence → « La capability qui porte ce besoin est cap-historique `[hypothèse]`. ». Done.
   **opp-018**: `capabilities: []` → `capabilities:` + `  - cap-administration`; sentence replaced with « … est cap-administration `[hypothèse]`. ». Done.
   **opp-019**: `capabilities: []` → `capabilities:` + `  - cap-super-agent`; sentence « Aucune capability existante ne couvre ce besoin `[hypothèse]`. » replaced with « … est cap-super-agent `[hypothèse]`. ». Done.

Note on item 5: the brief names the sentence « no existing capability fits » for these three files. opp-017 and opp-018 had it in the form « Aucune capability existante ne couvre ce besoin : celles qui restent viennent de l'ancienne direction `[hypothèse]`. », which I replaced in full, as the brief says. opp-019 had the short form, « Aucune capability existante ne couvre ce besoin `[hypothèse]`. », replaced the same way.

## Verification

```
$ grep -n "cap-\|Aucune capability" opp-01[4-9]-*.md
opp-014 …:8   - cap-navigation
opp-014 …:18  La capability qui porte ce besoin est cap-navigation `[hypothèse]`.
opp-015 …:8   - cap-navigation
opp-015 …:18  La capability qui porte ce besoin est cap-navigation `[hypothèse]`.
opp-017 …:8   - cap-historique
opp-017 …:19  La capability qui porte ce besoin est cap-historique `[hypothèse]`.
opp-016 …:8   - cap-historique
opp-016 …:19  La capability qui porte ce besoin est cap-historique `[hypothèse]`.
opp-019 …:8   - cap-super-agent
opp-019 …:18  La capability qui porte ce besoin est cap-super-agent `[hypothèse]`.
opp-018 …:8   - cap-administration
opp-018 …:18  La capability qui porte ce besoin est cap-administration `[hypothèse]`.
```

No « Aucune capability » sentence remains, and no `cap-consultation` remains in these six files.

## `check.py --paths` (the six files)

```json
{"findings": [], "counts": {"error": 0, "warning": 0, "info": 0}, "checked": 6}
```

0 error, 0 warning.

## Feedback

- 2026-10-20 · [?] method — The brief's item 4 says « or its close variant » for the Besoin sentence, but the brief does not say which variant to expect; I matched the exact sentence in each file, and all three matched — `product-knowledge/opportunities/opp-014`, `opp-015`, `opp-016`, « Besoin » section — Name the exact sentence in the brief, or say which variant to replace, so the match doesn't depend on reading the files first.
- 2026-10-20 · [+] method — The brief's item 5 pointed opp-018 at `cap-administration`, and the capability's own file confirms it: its intention and its requirement `req-027` cover the display of linked repositories — `product-knowledge/capabilities/cap-administration/capability.md` lines 13 and 15, `req-027-lister-les-repositories-lies-d-un-vault.md` — none; the link holds as written.
- 2026-10-20 · [+] tooling — `check.py --paths` accepts all six files in one call and reports one clean count — `uv run agf-method/scripts/check.py --paths <six files>` — none.
