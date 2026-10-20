# Editorial Lenses — Common Ground

Shared by the `structure` and `prose` lenses. Load this once; when both lenses run, the setup below is done once and serves both.

## Stance

Review a document as a clinical editor and return suggested fixes the author can accept or reject row by row. Two passes: **structure** (cuts, merges, moves, condensing — does the document's shape serve its purpose?) then **prose** (copy-edit for communication issues that impede comprehension). Which of the two run, and in what order, is decided by lens selection — see the skill's Execution section.

**Content is sacrosanct.** Never challenge ideas — only how they're organized and expressed. Propose, don't execute: the author decides what to accept.

The baseline style guide is the Microsoft Writing Style Guide; a style guide stated in the request wins for that run. Where the style guide in effect conflicts with a generic principle here — including the reader calibration — the style guide wins. Nothing overrides content being sacrosanct.

## Setup

1. Gather inputs: the content (required — a path or pasted text), plus whatever the request states: purpose, target audience, length target, reader type, style guide. If no reviewable content was provided, say so and stop. Request-level values win; `{workflow.reader_type}` fills the reader type and the Microsoft Writing Style Guide the style guide when the request leaves them unstated.
2. When the content is a file, get exact word counts — document total and per heading section — via `uv run {skill-root}/scripts/word_metrics.py <path>` (`--help` documents the output), and ground every word-impact estimate and the reduction summary in those numbers. If the content was pasted or the script cannot run, estimate and mark the numbers as estimates.
3. Infer purpose and audience from the content and standing context when not provided, and open the output with your one-sentence read — « ce document sert à aider [public] à [objectif] » — so the author can correct a wrong premise before acting on the findings.

## Reader calibration

Calibrate every finding to the reader type — stated in the request, else `{workflow.reader_type}` (`humans` by default).

**humans** (default) — optimize for clarity, flow, and natural progression. These elements serve comprehension and engagement; preserve them unless clearly wasteful, and flag any recommendation that would cut one:

- Visual aids: diagrams, images, and flowcharts anchor understanding
- Expectation-setting: "What You'll Learn" helps readers confirm they're in the right place
- Reader's journey: organize content as a linear progression, not a database
- Mental models: overview before details prevents cognitive overload
- Warmth: encouraging tone reduces anxiety for new users
- Whitespace: admonitions and callouts provide visual breathing room
- Summaries: recaps help retention; they're reinforcement, not redundancy
- Examples: concrete illustrations make abstract concepts accessible
- Engagement: flow techniques (transitions, variety) are functional, not fluff — they maintain attention

**llm** — optimize for precision and unambiguity. An LLM-targeted document may run longer where explicitness pays and shorter where warmth was cut:

- Dependency-first: define concepts before usage to minimize hallucination risk
- Cut emotional language, encouragement, and orientation sections
- Reference well-known standards ("conventional commits", "REST APIs") instead of re-teaching them; be explicit where a concept is not well-known — and either way, ground the expectation with an example
- Consistent terminology: same word for same concept throughout
- No hedging ("might", "could", "generally") — direct statements
- Prefer structured formats (tables, lists, YAML) over prose
- Unambiguous references: no unclear antecedents ("it", "this", "the above")

## Findings shape

The editorial lenses render as a findings table rather than the canonical JSON fields. One findings table serves both passes:

| Passe     | Texte d'origine                                             | Texte révisé                                       | Modifications                                                             |
| --------- | ----------------------------------------------------------- | -------------------------------------------------- | ------------------------------------------------------------------------- |
| structure | §Installation — section entière (~180 mots)                 | FUSIONNER dans §Mise en place                      | Répète les étapes d'installation ; une seule source (économise ~150 mots) |
| rédaction | Le système vont traiter les données et il gère les erreurs. | Le système traite les données et gère les erreurs. | Accord sujet-verbe corrigé ; « il » redondant retiré                      |

Everything in the table is French (the tags are CUT → COUPER, MERGE → FUSIONNER, MOVE → DÉPLACER, CONDENSE → CONDENSER, QUESTION → QUESTION, PRESERVE → CONSERVER).

Structure rows name the section or passage in **Texte d'origine** and carry the tagged disposition (with move target or condensed rewrite) in **Texte révisé**; prose rows quote the exact text and its revision. Order rows by comprehension impact; when a long document would produce more rows than an author can realistically act on, present the highest-impact rows and roll the rest into one closing line — « N autres corrections mineures ; demandez le détail. » Above the table, give the purpose/audience read plus — when the structure pass ran — the chosen structure model. When the structure pass ran, close with a summary: total recommendations, estimated reduction (words and % of original, computed from the word-metrics counts) if all are accepted, whether a provided length target is met, and any comprehension trade-offs (cuts that sacrifice reader engagement for brevity). A pass that finds nothing is a valid result; say so.

