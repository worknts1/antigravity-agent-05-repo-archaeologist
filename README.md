# Agent 05 — Context-Clean Codebase Archaeologist (`research` + `run_workflow` Fan-Out, 100% Free Tier)

Part of the **QuantaScale 5 Free Antigravity Agents** collection.

## Why ChatGPT / Claude Web Can't Build This
Pasting 30 files into a single chat floods the context window, blurs earlier instructions, and cannot guarantee every file gets scanned with a strict JSON schema.

## How It Works on Free Antigravity (`Gemini 4 Hydrogen`)
1. Use Antigravity's built-in read-only `research` subagent for quick multi-file discovery.
2. For 10–50+ files, run `archaeologist_workflow.py` via `run_workflow`—spawning one lightweight `flash` scanner per file concurrently with schema validation enforced by `finish`.
3. Only the clean 1-page Architecture Brief enters your main coding conversation!

## Verify Locally
```bash
python -m unittest discover -s tests -v
```
