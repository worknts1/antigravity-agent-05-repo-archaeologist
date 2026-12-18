# Antigravity run_workflow fan-out script for context-clean codebase mapping
# Execute via Antigravity's `run_workflow(ScriptPath=..., Args={"files": [...]})`

FILE_SCHEMA = {
    "type": "object",
    "required": ["file", "symbols", "risks"],
    "properties": {
        "file": {"type": "string"},
        "symbols": {"type": "array", "items": {"type": "string"}},
        "risks": {"type": "array", "items": {"type": "string"}},
    },
}

phase("1. Context-Clean Parallel File Mapping")
target_files = args.get("files", [])
mapped = await parallel(
    target_files,
    lambda f: agent(
        f"Read ONLY {f}. List top exported symbols and any security/bug risks. Call finish with JSON.",
        schema=FILE_SCHEMA,
        role=f"Map {f}",
        model="flash",
    ),
)

phase("2. Synthesize Architecture Brief")
summary = await agent(
    f"Combine these per-file maps into a concise 1-page architecture brief:\n{mapped}",
    schema={"type": "string"},
    role="Architecture Synthesizer",
    model="flash",
)
print(summary)
