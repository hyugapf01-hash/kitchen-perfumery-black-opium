#!/usr/bin/env python3
"""Kitchen Perfumery: an inspired-by Black Opium recipe (make.fun entry)."""

import os

ENTRY = """Black Opium-inspired perfume, 30 ml beginner batch (~20% strength).
Weigh (0.1 g kitchen scale) into a clean glass bottle:
Coffee CO2 extract 1.5 g (black coffee), vanillin powder 1.2 g (vanilla), jasmine absolute 0.8 g, orange blossom absolute 0.6 g, patchouli oil 0.8 g, cedarwood oil 0.6 g, pear ester (ethyl decadienoate) 0.3 g, pink pepper oil 0.2 g. Concentrate = 6.0 g; add 24 g perfumer's alcohol (96% ethanol).
Steps: alcohol in the bottle first, stir in vanillin until dissolved (warm-water bath helps, never a flame), add the rest, cap, shake well. Macerate dark/cool 3-4 weeks, shaking daily the first week; rest 2 days, then decant into a spray bottle, leaving sediment.
Safety: patch-test a drop on the inner elbow, wait 24 hours before wearing; stop if it itches/reddens. Flammable: keep from flames and heat. Avoid eyes and broken skin, do not ingest, keep from children. Jasmine/orange blossom carry natural allergens, so keep amounts as written (IFRA caution)."""

def main() -> None:
    assert ENTRY.strip(), "entry must not be blank"
    assert 1 <= len(ENTRY) <= 1000, f"entry length {len(ENTRY)} out of range"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
