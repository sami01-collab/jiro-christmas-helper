# Jiro the Christmas Helper

Sami's Advent of 0G agent, built across Doors I-VI (24-29 Dec 2026) on
0GM-2.0, launched at Door VII, The Sleigh Launch (30 Dec 2026).

## What it is

A remembering coding / bug-bounty agent: it saves why a decision was made
(the Door I letter, the Door II conversation, and the Door V decision
record) into 0GM-2.0 long-term memory, then recalls it in fresh sessions
with no chat history, so project decisions and their reasons are not lost
between sessions. It answers the Request for Builds: **a coding agent
that remembers why**.

## The seven doors

- I. The Mailroom (24 Dec): named the agent Jiro the Christmas Helper and
  wrote the Christmas letter - Sami's wish, dated 24 December 2026, is
  "Sami wins his first paid bug bounty in 2027", plus three things about
  Sami.
- II. The Toy Factory (25 Dec): gave the agent its own system prompt and
  had a real multi-turn conversation from my own code, ending with a
  7-day bug-bounty practice plan.
- III. The Library (26 Dec): saved the letter and conversation to
  0GM-2.0 memory in one large multi-turn call (89,190 memory-write
  tokens, over the 65,536 threshold).
- IV. The Whispering Gallery (27 Dec): fresh-session recall with no
  history - it quoted the wish and the 24 December 2026 date exactly.
- V. The Workbench (28 Dec): saved a session note and decision record -
  build one remembering agent across the seven doors, save on Door III,
  test recall on Door IV, to prove 0GM-2.0 memory across sessions before
  relying on it for real project decisions - then asked it back.
- VI. The Reindeer Stables (29 Dec): gave the agent its own function
  tool, `check_reindeer_feed`, and ran the tool loop: 0GM-2.0 called the
  tool for Dasher and answered from the tool result.
- VII. The Sleigh Launch (30 Dec): this repo, plus the Memory Card
  below.

## Memory Card (Door VII, 30 Dec 2026)

Fresh 0GM-2.0 call, no history, header `X-0G-Source-Id: advent-of-0g`,
question: "What was my Christmas wish?"

> Your Christmas wish was: **Sami wins his first paid bug bounty in 2027.**
>
> The date of your letter was **24 December 2026**.

## Run it

Python 3, no dependencies. Create an API key at pc.0g.ai on the account
that claimed the calendar, then:

```sh
export ZG_API_KEY=<your pc.0g.ai API key>
python3 agent.py ask "What was my Christmas wish?"
python3 agent.py tool "Please check whether Dasher the reindeer has been fed today, and tell me how much hay is left for him. Use your tool to check."
```

Every request sends the campaign header `X-0G-Source-Id: advent-of-0g`
to `https://router-api.0g.ai/v1` with model `0gm-2.0`. The key is read
from the environment only and is never stored in this repo.

#Adventof0G @0G_labs
