# Roadmap (OTA / PGA / BG only)

1. **Analytic pilot (this repo):** evolution loop, sensitivity ranking,
   independent verifier, negative controls, playbook retention.
2. **Open-PDK transistor pilot:** port one block (OTA first) to an open PDK,
   frozen specs, identical-budget A/B, PVT corners to 105 C.
3. **Mismatch / Monte Carlo:** offset, trim range, yield — sample counts
   labelled, never presented as yield proof beyond statistics.
4. **Layout:** unit fingers/multipliers, common-centroid, dummies, guards,
   density-aware floorplan; DRC/LVS/PEX; post-layout PVT/MC.
5. **Repeat** for PGA, then BG. A method is proven only when it transfers
   to a second block without spec relaxation.

Out of scope for now: ADC, LDO, comparator, POR, digital PnR, tapeout.
