# lmStudioPython

Learning to talk to a local AI model from Python, as the first step towards
building a small local agent.

- Model: Gemma 4 E2B (`google/gemma-4-e2b`, 3.2 GB) running in LM Studio
- Laptop: Asus VivoBook, Ryzen 7 5800H, 16 GB RAM, no separate graphics card
- Speed seen: about 17 tokens a second, first word in about 0.4 seconds

## How to run it

1. Open LM Studio and load Gemma.
2. Go to the Developer tab and switch on "Start server" (port 1234).
3. Run the script:

```
pip install requests
python sayHi.py
```

4. Type a question after `>>`.

Set `reasoning = "on"` or `"off"` at the top of the script.

## How the reply is shaped

The reply is a dictionary with 4 keys:

```
reply
├─ "model_instance_id"  → which model answered
├─ "output"             → a LIST of parts
│     ├─ [0] {"type": "reasoning", "content": "Gemma's notes..."}
│     └─ [1] {"type": "message",   "content": "the answer"}
├─ "stats"              → speed numbers (tokens, seconds)
└─ "response_id"        → a receipt number
```

With reasoning off, the notes part disappears, so the answer moves up to `[0]`.

## What I learned (16 Dec 2026)

- `response.json()` gives a dictionary you can dig into. `json.dumps()` turns
  it back into text, which is only useful for printing.
- Asking for `[1]` when the list only has one item crashes with
  `IndexError: list index out of range`.
- The reasoning setting lives in what I send, not in the reply, so the if
  checks my own variable.
- `if reasoning:` is always True for `"off"`, because any string with letters
  in it counts as True. You have to compare: `if reasoning == "on":`.
- Small models get facts wrong confidently. Gemma put the whale shark in the
  hammerhead family. An agent will need a checking step.

## Status

- Proven: reasoning off and on both print the answer, and my own question works
- Next: a `while` loop so it keeps asking questions
- Parked: an input menu for choosing on/off (it has an `or`/`and` bug to fix)
- Later: tools, then the full agent loop (think, act, check, repeat)
