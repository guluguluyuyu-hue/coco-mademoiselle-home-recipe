"""Write the Coco Mademoiselle inspired-by home recipe entry."""

import os

ENTRY = """MADEMOISELLE AT HOME (original inspired-by, not the commercial formula)
Buy online/craft store: oils below (rose+jasmine as cheap 10% dilutions), perfumer's alcohol, 30ml spray bottle, pipettes.
100 drops: TOP Sicilian orange 14, bergamot (FCF) 18; HEART May rose 12, jasmine 10, lychee 8; BASE patchouli 6, vetiver 4, vanilla 12, white musk 16 (=100).
In bottle add base, then heart, then top—but hold back half the citrus. Add 20ml alcohol (~20% extrait), cap, shake 30 seconds.
Rest dark 24h, add reserved citrus (keeps the sparkle), shake; macerate 3–5 days, shaking daily. Lychee bridges citrus into rose-jasmine; patchouli-vetiver dries down to vanilla-musk powder.
Patch-test first; 2 sprays neck/wrists, don't rub. Store cool, dark, upright; use within a year. Too sharp? +4 musk."""

# Concentrate proportions (drops) exactly as stated in ENTRY, in entry order:
# Sicilian orange, bergamot, May rose, jasmine, lychee,
# patchouli, vetiver, vanilla, white musk.
PROPORTIONS = (14, 18, 12, 10, 8, 6, 4, 12, 16)


def self_check() -> None:
    """Fail loudly before writing if the entry would break a gate."""
    # Gate: entry must be 1..800 characters.
    assert 1 <= len(ENTRY) <= 800, f"entry is {len(ENTRY)} chars, need 1..800"
    # Recipe sanity: drops must total 100 so the stated "=100" holds.
    assert sum(PROPORTIONS) == 100, f"proportions sum to {sum(PROPORTIONS)}, need 100"
    assert all(part > 0 for part in PROPORTIONS), "every proportion must be positive"
    # Completeness: a usable home recipe must state its dilution, a
    # maceration/rest step, and a skin-safety note, not just the drop counts.
    lowered = ENTRY.lower()
    for required in ("20ml alcohol", "macerate", "patch-test", "not the commercial formula"):
        assert required in lowered, f"entry must mention {required!r}"


def main() -> None:
    self_check()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
