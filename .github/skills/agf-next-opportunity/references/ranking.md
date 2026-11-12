# Ranking criteria

Read by the ranking step of `SKILL.md`.
The ranking proposes and the PM decides: the criteria below guide the order, they are not a formula, and nothing is stored.

## Criteria

1. **Breadth of evidence.** The number of distinct organisations that asked.
   An organisation asking again adds recency, not breadth.
2. **Recency.** The date of the latest request: a request from the last weeks weighs more than one from months ago.
3. **Nearest deadline still ahead.** A deadline in the future counts, the nearest first, with the days left computed from today's date.
   A past deadline is shown as « échéance dépassée » and does not count as urgency.
   An opportunity with no deadline is not penalised; it simply has no urgency to show.
   The `Échéance déclarée` (the version or period the team aims at) and the `horizon` field (`now`, `next`, `later`, `null`, the PM's decision) are shown next to the deadline and are not urgency: the ranking does not order by them, and an opportunity whose horizon is `later` is not ranked down for it; the tension with its evidence is stated.
4. **Expected impact.** High when it points to the outcome of the PRD's `## Outcomes` row whose Rôle is `north star`, medium for other listed outcomes (the `out` of each `outcomes` entry; its `delta` is read as context) or capabilities, unknown when none is listed.
   Impact read from the links alone is a `[hypothèse]`.

## Order

Take the criteria in this order: evidence (distinct organisations, then recency), the nearest deadline still ahead, then expected impact.
Weigh each by judgment, with its reasons shown, not as a fixed priority: a near deadline can outweigh wider evidence, and impact separates close cases.
When a deadline is near and the evidence is thin, say so rather than hiding the tension: the PM chooses.

## Ties

Never break a tie silently.
Show tied opportunities on the same rank (« ex æquo »), say on which criteria they are equal and which one differs least, and ask the PM to choose.

## Wording of the reasons

One or two sentences per opportunity, in French, citing the IDs, with the figures and the origin tags of the evidence.
Say what is missing (« pas d'échéance connue », « aucun outcome rattaché ») rather than guessing it.
Name no person: roles and organisations only.

Examples:

- « opp-003 passe en premier : 3 organisations distinctes l'ont demandée, la dernière il y a 9 jours, et une échéance dans 21 jours (obligation réglementaire [document]). L'impact est probablement élevé (outcome de la north star rattaché) [hypothèse]. »
- « opp-005 et opp-007 sont ex æquo : 2 organisations chacune, sans échéance ; seul l'impact les sépare, inconnu pour opp-007. Laquelle prendre ? »
- « opp-002 est en dernier : une seule organisation, la dernière demande date de 5 mois, et son échéance est dépassée. »
