"""CLI: demo | banchan <file.json> | grafico [path] | serve | --version."""
import json
import sys

from . import __version__
from .core import demo_input, plan
from .grafico import grafico_svg
from .server import serve


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    filtered = []
    i = 0
    while i < len(args):
        if args[i] == "--lang":
            if i + 1 >= len(args) or args[i + 1] not in ("en", "pt", "es"):
                print("error: --lang must be en, pt or es", file=sys.stderr)
                return 1
            i += 2
        else:
            filtered.append(args[i])
            i += 1
    args = filtered
    try:
        if not args:
            raise ValueError("usage: ara1962 demo|banchan <file.json>|grafico [path]|serve|--version")
        command = args[0]
        if command in ("--version", "version"):
            print(f"ara1962 {__version__}")
        elif command == "demo":
            print(json.dumps(plan(demo_input()), indent=2))
        elif command == "banchan":
            if len(args) < 2:
                raise ValueError("usage: ara1962 banchan <file.json>")
            with open(args[1], encoding="utf-8") as fh:
                print(json.dumps(plan(json.load(fh)), indent=2))
        elif command == "grafico":
            path = args[1] if len(args) > 1 else "assets/grafico.svg"
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(grafico_svg())
        elif command == "serve":
            serve()
        else:
            raise ValueError(f"unknown command: {command}")
    except (ValueError, KeyError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 0
