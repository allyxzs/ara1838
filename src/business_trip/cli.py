"""CLI of ARA 1838 Business Trip Planner: demo | plan <file.json> | grafico [file] | serve."""
import json, sys
from .core import analyze, DEMO, report, chart_svg
from .server import serve

def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    args = []
    i = 0
    while i < len(argv):
        if argv[i] == "--lang" and i + 1 < len(argv):
            i += 2; continue
        args.append(argv[i]); i += 1
    cmd = args[0] if args else "demo"
    if cmd in ("--version", "version"):
        print("ara1838 1.0.0"); return 0
    if cmd == "demo":
        print(report(analyze(DEMO)), end=""); return 0
    if cmd in ("plan", "analyze"):
        if len(args) < 2:
            print("usage: ara1838 plan exemplo/trip.json", file=sys.stderr); return 2
        with open(args[1], encoding="utf-8") as f:
            data = json.load(f)
        print(report(analyze(data)), end=""); return 0
    if cmd == "grafico":
        out = args[1] if len(args) > 1 else "assets/grafico.svg"
        with open(out, "w", encoding="utf-8") as f:
            f.write(chart_svg(analyze(DEMO)))
        print("wrote", out); return 0
    if cmd == "serve":
        serve(); return 0
    print("commands: demo | plan <file.json> | grafico [file.svg] | serve | --version", file=sys.stderr)
    return 2
