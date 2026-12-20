"""Entry: one comedy line, make.fun competition entry."""
import os
from pathlib import Path
LINE = """The plan is the router blinking red, me whispering it is fine, and the whole family discovering how strong the cellular data caps really are."""
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE, encoding="utf-8")
