#!/usr/bin/env python3
"""Sauvage at Home: one DIY recipe recreating the Dior Sauvage scent.

Writes a single short inspired-by recipe to /output/entry.txt.
Python 3.13 stdlib only. Deterministic: same output on every run.
"""

import os
from pathlib import Path

ENTRY = """Sauvage at Home — Inspired-by Eau de Toilette (20%)

Top: Calabrian bergamot. Heart: Sichuan pepper, lavender, star anise. Base: ambroxan, vanilla.

Concentrate (makes 10 ml): bergamot essential oil 24 drops, lavender 12 drops, Sichuan pepper CO2 extract 6 drops, star anise 4 drops, ambroxan 0.3 g, vanilla absolute 0.5 g. Mix in a glass bottle in this order: vanilla and ambroxan first, then star anise, lavender, pepper, bergamot last.

Macerate: cap, shake daily, rest 2 weeks in a cool dark place.

Dilute: add 40 ml perfumer's alcohol (190 proof) to the 10 ml concentrate for a 20% eau de toilette. Shake, rest 48 hours, then chill-filter through a coffee filter if cloudy.

Safety: patch-test a drop on your inner arm and wait 24 hours. Alcohol is flammable — no flames, mix with ventilation. Store in a dark glass bottle, away from heat and children. Bergamot is phototoxic: avoid sun on sprayed skin.
"""


MAX_ENTRY_CHARS = 2000


def validate_entry(text: str) -> str:
    """Validate the recipe before anything is written.

    The entry must be one coherent recipe: non-empty, non-whitespace,
    1-2000 characters, with a title line and body lines. Fail loudly
    instead of writing a bad entry.
    """
    if not text or not text.strip():
        raise SystemExit("error: entry is empty or whitespace-only")
    if len(text) > MAX_ENTRY_CHARS:
        raise SystemExit(
            f"error: entry is {len(text)} chars, over the {MAX_ENTRY_CHARS}-char limit"
        )
    body_lines = [line for line in text.splitlines() if line.strip()]
    if len(body_lines) < 3:
        raise SystemExit("error: entry is not one coherent recipe (too few lines)")
    return text


def resolve_output_dir() -> Path:
    """Honor MAKEFUN_OUTPUT_DIR first, then OUTPUT_DIR, then /output."""
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return Path(value)
    return Path("/output")


def main() -> None:
    text = validate_entry(ENTRY.strip() + "\n")
    out_dir = resolve_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(text, encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    if written != text:
        raise SystemExit("error: read-back check failed: entry.txt differs from entry")
    print(f"wrote {target} ({len(text)} chars)")


if __name__ == "__main__":
    main()
