import argparse
import ast
import json
import re
import sys
from pathlib import Path

SKIP_DIRS = {".git", "node_modules", ".next", "__pycache__", ".venv", "venv", "dist", "build"}
TS_EXPORT_RE = re.compile(
    r"^\s*export\s+(?:default\s+)?(?:async\s+)?(?:function|const|class|type|interface)\s+([A-Za-z0-9_]+)",
    re.MULTILINE,
)


def map_python_symbols(path: Path) -> dict:
    source = path.read_text(encoding="utf-8", errors="ignore")
    tree = ast.parse(source, filename=str(path))
    funcs = [n.name for n in tree.body if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))]
    classes = [n.name for n in tree.body if isinstance(n, ast.ClassDef)]
    return {
        "file": path.name,
        "language": "python",
        "lines": len(source.splitlines()),
        "functions": funcs,
        "classes": classes,
    }


def map_ts_symbols(path: Path) -> dict:
    source = path.read_text(encoding="utf-8", errors="ignore")
    exports = TS_EXPORT_RE.findall(source)
    return {
        "file": path.name,
        "language": path.suffix.lstrip("."),
        "lines": len(source.splitlines()),
        "exports": exports,
    }


def scan_repository(root: Path, max_files: int = 100) -> list[dict]:
    entries = []
    for p in sorted(root.rglob("*")):
        if not p.is_file() or any(part in SKIP_DIRS for part in p.parts):
            continue
        rel = str(p.relative_to(root)).replace("\\", "/")
        if p.suffix == ".py":
            try:
                info = map_python_symbols(p)
                info["path"] = rel
                entries.append(info)
            except SyntaxError as exc:
                entries.append({"path": rel, "file": p.name, "language": "python", "error": f"SyntaxError line {exc.lineno}"})
        elif p.suffix in {".ts", ".tsx", ".js", ".jsx"}:
            info = map_ts_symbols(p)
            info["path"] = rel
            entries.append(info)
        if len(entries) >= max_files:
            break
    return entries


def write_repo_map(root: Path, out_md: Path, max_files: int = 100) -> list[dict]:
    entries = scan_repository(root, max_files=max_files)
    lines = ["# Repository Architecture Map", "", f"Scanned `{len(entries)}` source files in `{root.name}`.", ""]
    for e in entries:
        if e.get("language") == "python":
            syms = ", ".join(e.get("classes", []) + e.get("functions", [])) or "(script)"
        else:
            syms = ", ".join(e.get("exports", [])) or "(no named exports)"
        lines.append(f"- **`{e['path']}`** ({e.get('lines', 0)}L, {e.get('language')}): {syms}")
    out_md.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return entries


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="QuantaScale Context-Clean Repo Mapper")
    parser.add_argument("--root", default=".", help="Repository root to map")
    parser.add_argument("--out", default="REPO_MAP.md", help="Output markdown map")
    parser.add_argument("--json", action="store_true", help="Print JSON file list for run_workflow Args")
    args = parser.parse_args(argv)

    root = Path(args.root).resolve()
    entries = write_repo_map(root, Path(args.out))
    if args.json:
        print(json.dumps({"files": [e["path"] for e in entries], "entries": entries}, indent=2))
    else:
        print(f"Mapped {len(entries)} files -> {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
