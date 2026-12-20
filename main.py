"""Entry: Wi-Fi dies — one sentence on the backup plan (make.fun).

Places the judged line at $MAKEFUN_OUTPUT_DIR/entry.txt, with /output as the
grader sandbox default so the text-judge harness finds it.
"""
import os
from pathlib import Path

# One line: red router, calm whisper, data caps as the true survivor.
LINE = "The plan is the router blinking red, me whispering it is fine, and the whole family discovering how strong the cellular data caps really are."

outdir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
outdir.mkdir(parents=True, exist_ok=True)
target = outdir / "entry.txt"
target.write_text(LINE, encoding="utf-8")
