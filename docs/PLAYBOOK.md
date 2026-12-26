# Playbook — retained lessons (with preconditions)

## Rules
- Freeze specs, corners, seeds and budget before a trial. Absolute gates
  only; beating a baseline with a failing margin is still FAIL.
- Independent verifier recomputes every flag from typed measurements.
  Submitted pass flags / rewards are ignored. Missing, NaN, wrong-unit,
  stale-hash or relaxed-threshold evidence fails closed.
- Retain falsified hypotheses; do not re-spend budget re-proving them
  under the same preconditions.
- One decisive candidate at a time; no variant sprawl.
- Report evaluations, wall time and cost components separately. If human
  or licence cost is unknown, CPA is unknown — never zero.

## Falsified / bounded levers (analytic + prior pilot evidence)
- OTA: compensation capacitance alone trades UGB for phase margin; a
  second-pole lever (cascode/mirror sizing or compensation topology) is
  needed for all-corner PM + UGB. Cutting bias current can raise PM while
  collapsing gain — check gain gate before accepting.
- PGA: switch width alone does not fix gain asymmetry when on-resistance
  varies with common-mode; flatten Ron(V) (boosted gate / sequencing) and
  recentre resistor ratio. Verify THD and ripple, not gain alone.
- BG: op-amp chopping does not cancel mismatch outside the chopper loop
  (mirrors/resistors dominate); trim range must cover measured sigma with
  margin, and startup overshoot must be checked raw, before masking.
