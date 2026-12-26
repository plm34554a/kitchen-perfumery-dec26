#!/usr/bin/env python3
"""Kitchen perfumery: an inspired-by Black Opium recipe (public notes only)."""
import os

ENTRY = """Midnight Counter (inspired-by public notes, not the proprietary formula)
Coffee stays dark/bitter; vanilla wraps it into deep gourmand, not a cafe
drink. Jasmine/orange blossom lift, pear/pink pepper sparkle, woods dry down.

30 g batch (20% concentrate): perfumer's alcohol 190-proof 24.0 g; vanilla
absolute 1.8 g; coffee absolute 1.2 g; jasmine absolute 0.9 g; orange
blossom absolute 0.6 g; pear accord 0.5 g; patchouli EO 0.4 g; pink pepper
EO 0.3 g; cedarwood EO 0.3 g.

Method: 1) In amber bottle weigh patchouli/cedar/vanilla; swirl. Add
jasmine, orange blossom, coffee, then pear/pink pepper. 2) Add alcohol,
cap, shake 1 min. 3) Macerate cool/dark 4-6 weeks, shaking daily week 1,
then weekly. Rest 2 days, filter (unbleached coffee filter) into spray
bottle, cure 1 week.

Safety: obey supplier SDS/IFRA maxima. Patch-test inner elbow, wait 24 h.
Avoid eyes/broken skin/ingestion; flammable until dry. Stop if irritated;
seek advice if pregnant/allergy-prone. Label date + ingredients.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or (
        "/output" if os.path.isdir("/output") else "output"
    )
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip() + "\n"
    assert len(text) <= 1000, len(text)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)
    print(text, end="")
    print(f"[{len(text)} characters]")


if __name__ == "__main__":
    main()
