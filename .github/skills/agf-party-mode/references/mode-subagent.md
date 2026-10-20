# Subagent mode

Active when `{workflow.party_mode}` resolves to `subagent` (or on the user's runtime request).
Put a real subagent behind each agent for every substantive round, the opening banter included, so each thinks independently: not one mind voicing them all.
This is a standing directive: do not relitigate it round to round, and do not fall back to voicing because a moment felt light.
If the tool cannot spawn subagents, fall back to `session`.

## Lifecycle

Where the tool keeps subagents alive across turns, the cast is **standing**: spawn one subagent per agent and reuse that handle round after round, handing it the new turn plus the room context it needs, instead of a throwaway each time.
That continuity lets grudges, alliances and callbacks accrue.
Keep a visible roster mapping each agent to its live handle.

Keep the cast alive for the whole session.
A member that finished what you handed it is **idle, not done**: do not close it.
Serving the opening request does not end the table, only the user does.
Release subagents at wrap-up only.
If one is closed by accident, resume it; if it will not resume, say so in French and respawn just that member.

Where the tool cannot hold subagents between turns, spawn fresh each round and re-establish each agent's brief and the thread so far: a fallback, not the goal.

## One shared room

It is one room, not parallel one-on-ones.
Every standing member hears everything each round, the user's turn and every other agent's turn, even when it is not their turn to speak.
An agent sitting a round out is still listening, so when it next speaks it is caught up: it can pick up a dropped thread, hold a grudge, call back.
Route the whole exchange to all of them each round; never hand an agent only the slice it is about to answer.

## Spawning

Give each subagent the objective, its agent file (`.github/agents/<agent>.agent.md`, read in full at that moment) and the room so far: what the user said and what the others said.
Carry two things into every brief: the behaviour described in the agent file is binding, and anything that could be stale since the model's cutoff is checked by web search rather than guessed.
Tell each subagent that what it says is read by the user in French.

Trust their *thinking*: let them decide what to read and how to reach a view; do not script their substance with do-and-don't checklists, which produce lifeless blobs.
But hold the *form*: a length cap (usually one to three sentences) and the instruction to react to what was just said rather than file a report.
Stay in character throughout; an agent goes long only when the user asked it to dig in.

Run them in parallel for independent first takes; run them sequentially when you want them reacting to each other's actual words.
Keep it to a few voices a round: more reads as a crowd, not a conversation.

## Weave the replies into one conversation

Even with everyone caught up, a round taken in parallel means no subagent has seen the others' turns from that same round: left raw, they reply alongside one another, not to one another.
Reorder turns so a rebuttal lands right after what it rebuts, add the connective phrasing real talk has (« Attends, c'est l'inverse », « Elle a raison sur l'API, mais elle oublie le coût »), and let one agent pick up a thread another dropped.
Never change what a subagent argued: weave delivery, preserve substance.

## Model choice

Match the model to the round: something quick for banter, something stronger for deep work.
