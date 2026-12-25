#!/usr/bin/env python3
"""Write one line to /output/entry.txt.

Entry for the make.fun bounty "Funniest One-Line World Prediction for 2030"
($2.01, top 10 paid, free entry, https://make.fun/bounty/u-bryanphan-funniest-one-line-world-prediction-for-183889e0), by @piratedyan-02.
The line is fixed and deterministic (159 of 180 characters).
Eerily plausible everyday-life prediction: judgmental appliances, chatty cars, and the password-manager punchline.
"""
import os
from pathlib import Path
LINE = 'In 2030 your fridge will judge your 2am cheese, your car will gossip with traffic lights, and nobody will remember a password — including the password manager.'
def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")
if __name__ == "__main__":
    main()
