# analog-evo

Self-evolving analog design pilot for **only three blocks: OTA, PGA, and bandgap (BG)**.

Goal: prove, block by block, whether an agent loop that (1) proposes bounded
sizing changes, (2) measures sensitivities, (3) retains falsified hypotheses
with preconditions, and (4) is judged by an independent verifier against
frozen absolute specs can repeatedly deliver manufacturable analog blocks.

## Honest status
- Research pilot. **Not production, not silicon-qualified.**
- Models in `src/analog_evo/models.py` are generic analytic (square-law /
  first-order) models for method development. They contain **no proprietary
  PDK data, no foundry models, and no paper PDFs**.
- Real qualification requires a licensed/open PDK, transistor-level PVT/MC,
  layout DRC/LVS/PEX, and post-layout verification — none claimed here.
- A relative improvement is never a pass. Only frozen absolute gates pass.

## Run
```bash
python3 -m unittest discover -s tests -v
PYTHONPATH=src python3 -m analog_evo.pilot
```
The pilot evolves OTA / PGA / BG sizing under identical evaluation budgets
(grid vs sensitivity-guided) and writes `results/pilot_results.json`.

## Layout
- `specs/` frozen absolute gates per block
- `src/analog_evo/models.py` generic analytic OTA/PGA/BG models
- `src/analog_evo/evolve.py` bounded evolution loop + playbook retention
- `src/analog_evo/evidence_adapter.py` independent verifier (immutable
  acceptance manifest, hash-bound evidence, fail-closed negative controls)
- `docs/PLAYBOOK.md` retained lessons and falsified hypotheses
- `docs/ROADMAP.md` path from analytic pilot to real PDK qualification

## License
MIT. Upstream inspiration: self-evolving EDA methodology (independent
referee, frozen candidate/evidence binding, regression-preserving playbook).
No upstream code or paper text is copied here.
