"""Exact-text edits to a file. Usage: python apply_edits.py <file> <edits.json>
edits.json is a list of [old, new]; each old must appear exactly once at the time it is applied.
Keeps the file's line endings (writes \n as-is)."""
import sys, json, pathlib

p = pathlib.Path(sys.argv[1])
s = p.read_bytes().decode("utf-8")
E = json.loads(pathlib.Path(sys.argv[2]).read_text(encoding="utf-8"))
for old, new in E:
    n = s.count(old)
    if n != 1:
        sys.exit(f"NOTHING WRITTEN. expected 1, found {n}: {old[:90]}")
    s = s.replace(old, new)
p.write_bytes(s.encode("utf-8"))
print(f"applied {len(E)} edits")
