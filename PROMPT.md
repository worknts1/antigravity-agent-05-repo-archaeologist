# Ready-to-Copy CLI & Antigravity Prompts (Free Tier: Gemini 4 Hydrogen)

## 1. Instant Zero-Token Local Repo Map (Works Standalone Anywhere)
Run inside any Python or TypeScript/Next.js repo to generate a compact `REPO_MAP.md`:
```bash
python local_mapper.py --root . --out REPO_MAP.md
```
Or get a clean JSON file list for Antigravity workflows:
```bash
python local_mapper.py --root . --json
```

---

## 2. Copy-Paste Prompt — Context-Clean Codebase Audit in Antigravity
Open any unfamiliar codebase in Antigravity (**Gemini 4 Hydrogen**) and paste:

```text
First use the read-only `research` subagent (or run `python local_mapper.py --root . --json` and pass the file list into `run_workflow` with `archaeologist_workflow.py`) so raw file contents stay out of our main conversation.
Return only a 1-page Architecture Brief listing key entrypoints, data models, auth boundaries, and top 3 risks.
```
