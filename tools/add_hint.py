"""Append a keyword hint to the W(...) call that starts on a given line: add_hint.py data/src/ai.py 10 autoperson=False"""
import ast, sys

path, line, hint = sys.argv[1], int(sys.argv[2]), sys.argv[3]
src = open(path, encoding="utf-8").read()
lines = src.splitlines(keepends=True)
call = next(n for n in ast.walk(ast.parse(src)) if isinstance(n, ast.Call) and n.lineno == line)
key = hint.split("=")[0]
if any(k.arg == key for k in call.keywords):
    sys.exit(f"{path}:{line} already has {key}")
el, ec = call.end_lineno - 1, call.end_col_offset - 1  # position of the closing ")"
row = lines[el].encode("utf-8")
lines[el] = (row[:ec].decode("utf-8").rstrip().rstrip(",") + f", {hint}" + row[ec:].decode("utf-8"))
open(path, "w", encoding="utf-8").write("".join(lines))
print(f"{path}:{line} += {hint}")
