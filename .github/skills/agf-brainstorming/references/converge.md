# Converging: narrow and decide

Load this when divergence is spent and the user wants to narrow the field, or asks to « décider », « prioriser », « choisir » or « rendre concret ».
The whole catalogue is *divergent* by design (it generates); this is the deliberate opposite phase, and keeping the two apart is the point.
Never run convergence while ideas are still flowing, and never let it leak into a generating batch: premature judgment is what kills good ideas.
The session log is the canonical record; everything here works from it.

**The stance holds.** In **Animateur** you run the convergence *on the user's verdicts*: you structure and prompt, they judge; never rank for them.
In **Partenaire créatif** you weigh in too, each call logged by author.
In **Idéer pour moi** you converge yourself and show the result, then offer to keep going.

## How to run it

First, reflect the field back: pull the live candidates from the log (include the odd and buried ones, not just the recent obvious ones) so there is a concrete set to work on.
Then pick **one** convergence move that fits the goal: do not hand the user a menu of methods; choose the one that suits *this* decision and name it, in French.
Run it to a result, log the outcome, and stop when a clear short-list or single direction emerges.

Pick by what the decision needs:

- **Regroupement par affinités**: when there are many scattered ideas, group them into themes, name each cluster and surface the through-line.
  Often the right *first* move, to turn a pile into a handful.
- **Impact–effort**: when the goal is action, place each candidate on impact versus effort; harvest high-impact, low-effort first, park the rest.
- **Test NUF**: when novelty matters, score each idea on Nouveauté, Utilité, Faisabilité (1 to 10 each); the totals expose the quiet winners and the dazzling-but-doomed.
- **Classement forcé / vote par points**: when you just need a ranked top N, make the ideas compete, no ties (a literal dot vote when it is genuinely a group).
- **PMI (Plus / Moins / Intéressant)**: when one strong candidate needs pressure-testing before commitment, list its pluses, minuses and the merely interesting, then judge.
- **MoSCoW**: when scoping a build, sort into « Doit », « Devrait », « Pourrait » and « Ne sera pas fait cette fois ».

Log the surviving directions and the reasoning with `uv run {project-root}/agf-method/scripts/memlog.py append --session <name> --input -` and `{"text": "<one-line gist>", "type": "decision"}` (with `by` in Partenaire créatif).
Two or three convergence moves chained is fine (e.g. cluster, then score the clusters); more than that is usually over-processing.

## Then wrap up

Once a short-list or direction is settled, **load `references/finalize.md`** and run it last: the synthesis, the opportunities and the promotion audit build on the decisions you just logged.
Convergence narrows; wrap-up captures and ships.
