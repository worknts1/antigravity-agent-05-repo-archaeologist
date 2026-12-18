# Agent 05 — Context-Clean Codebase Archaeologist (`local_mapper` + `run_workflow`, 100% Free Tier)

Part of the **QuantaScale 5 Free Antigravity Agents** toolkit.

## Why ChatGPT / Claude Web Can't Build This
Pasting 30 files into a single chat floods the context window, blurs earlier instructions, and cannot guarantee every file gets scanned with a strict JSON schema.

## How It Works Both Standalone & in Antigravity
1. **Standalone CLI (`local_mapper.py`):** Instantly extracts Python AST + TypeScript/JS exports across any repo into a compact `REPO_MAP.md` (`0` AI tokens used).
2. **Antigravity Fan-Out (`archaeologist_workflow.py`):** Runs `run_workflow` to scan every file concurrently via lightweight `flash` workers with strict `FILE_SCHEMA` enforcement—keeping your main coding context crystal clean.

## Ready Prompts & Verification
See [`PROMPT.md`](./PROMPT.md).
```bash
python local_mapper.py --root . --out REPO_MAP.md
python -m unittest discover -s tests -v
```
