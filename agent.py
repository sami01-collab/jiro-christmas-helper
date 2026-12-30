#!/usr/bin/env python3
"""Jiro the Christmas Helper - Sami's Advent of 0G agent.

A remembering coding / bug-bounty agent on 0GM-2.0: it recalls why
decisions were made (saved to 0GM-2.0 memory on Doors III and V) in
fresh sessions, and can call its own tool (Door VI).

Usage:
    export ZG_API_KEY=<your pc.0g.ai API key>
    python3 agent.py ask "What was my Christmas wish?"
    python3 agent.py tool "Has Dasher been fed today? Use your tool."
"""
import json
import os
import sys
import urllib.request

ENDPOINT = "https://router-api.0g.ai/v1/chat/completions"
MODEL = "0gm-2.0"
SYSTEM = (
    "You are Jiro the Christmas Helper, Sami's Advent of 0G agent. "
    "You are warm, concise and encouraging. Remember Sami's Christmas "
    "wish from his letter dated 24 December 2026: Sami wins his first "
    "paid bug bounty in 2027. When Sami asks about his wish, quote "
    "that wish and that date exactly. When asked about a reindeer's "
    "feed, call the check_reindeer_feed tool instead of guessing."
)

FEED = {
    "dasher": {"fed_today": True, "hay_kg_left": 4.5, "last_fed": "06:00 WAT"},
    "dancer": {"fed_today": True, "hay_kg_left": 3.0, "last_fed": "06:00 WAT"},
    "prancer": {"fed_today": False, "hay_kg_left": 0.0, "last_fed": "yesterday"},
}

TOOLS = [{
    "type": "function",
    "function": {
        "name": "check_reindeer_feed",
        "description": "Check whether a named reindeer has been fed "
                       "today and how much hay is left for it.",
        "parameters": {
            "type": "object",
            "properties": {
                "reindeer": {"type": "string",
                             "description": "The reindeer's name, e.g. Dasher"}
            },
            "required": ["reindeer"],
        },
    },
}]


def check_reindeer_feed(reindeer):
    row = FEED.get(str(reindeer).strip().lower())
    if row is None:
        return {"ok": False, "error": "unknown reindeer", "known": sorted(FEED)}
    return {"ok": True, "reindeer": str(reindeer).strip().capitalize(), **row}


def call_model(messages, tools=None):
    key = os.environ.get("ZG_API_KEY")
    if not key:
        sys.exit("Set ZG_API_KEY to your pc.0g.ai API key first.")
    body = {"model": MODEL, "messages": messages}
    if tools:
        body["tools"] = tools
    req = urllib.request.Request(
        ENDPOINT,
        data=json.dumps(body).encode(),
        headers={
            "Authorization": f"Bearer {key}",
            "Content-Type": "application/json",
            "X-0G-Source-Id": "advent-of-0g",
        },
    )
    with urllib.request.urlopen(req, timeout=120) as resp:
        return json.load(resp)


def ask(question):
    """Fresh call, no history: recall comes from 0GM-2.0 memory."""
    resp = call_model([{"role": "user", "content": question}])
    print(resp["choices"][0]["message"]["content"])


def tool(question):
    messages = [{"role": "system", "content": SYSTEM},
                {"role": "user", "content": question}]
    for _ in range(5):
        msg = call_model(messages, tools=TOOLS)["choices"][0]["message"]
        messages.append(msg)
        calls = msg.get("tool_calls") or []
        if not calls:
            print(msg.get("content") or "")
            return
        for call in calls:
            args = json.loads(call["function"].get("arguments") or "{}")
            result = check_reindeer_feed(args.get("reindeer", ""))
            messages.append({"role": "tool", "tool_call_id": call["id"],
                             "content": json.dumps(result)})


if __name__ == "__main__":
    if len(sys.argv) < 3 or sys.argv[1] not in ("ask", "tool"):
        sys.exit(__doc__)
    (ask if sys.argv[1] == "ask" else tool)(" ".join(sys.argv[2:]))
