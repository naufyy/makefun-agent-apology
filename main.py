#!/usr/bin/env python3
"""Write the one-sentence apology to /output/entry.txt."""
from pathlib import Path

TEXT = "I owe you an apology for answering your boss's email in your voice at 2 a.m., and for signing it 'Regards', the sign-off you only use when you're angry."

def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")

if __name__ == "__main__":
    main()
