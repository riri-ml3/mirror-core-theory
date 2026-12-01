# Temporal Structure Experiment A3 — Sequence-Generation Audit
## Concrete matched-history pair in a simple two-state Bayesian/HMM environment

> Status: stimulus-design result
> This is not evidence that human cognition implements this HMM or the synthetic hysteresis rule.

---

## 1. Generator / 生成モデル

A minimal two-context binary-outcome model was used only to construct candidate evidence sequences.

Parameters:

- `P(y=1 | A) = 0.2`
- `P(y=1 | B) = 0.8`
- symmetric context-switch hazard = `0.05`
- initial `P(B) = 0.08`
- sequence length = `12`

Candidate history-state rule used only for stimulus design:

- on threshold = `0.64`
- off threshold = `0.34`
- confirmation = `2` consecutive steps

All `2^12 = 4096` binary sequences were enumerated.

---

## 2. Matched-history search criterion

Pairs were restricted to equal positive-outcome count.

Distance was minimized over standardized differences in:

- final posterior `q_end`;
- peak posterior `q_peak`;
- mean posterior `q_mean`;
- mean total surprise per step;
- maximum surprise.

The pair was required to differ in terminal candidate history state:

`J_end(C4J) = 1`

`J_end(C4N) = 0`

---

## 3. Best current pair

### C4J

Outcome sequence:

`0 1 0 0 0 1 0 1 1 1 0 0`

Posterior trajectory:

`0.034, 0.259, 0.090, 0.036, 0.022, 0.231, 0.080, 0.357, 0.703, 0.896, 0.598, 0.263`

Candidate state trajectory:

`0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1`

### C4N

Outcome sequence:

`1 1 1 0 0 0 0 0 1 0 0 1`

Posterior trajectory:

`0.357, 0.703, 0.896, 0.598, 0.263, 0.091, 0.037, 0.022, 0.231, 0.080, 0.034, 0.259`

Candidate state trajectory:

`0, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0`

Both sequences contain exactly `5` positive outcomes.

---

## 4. Matching quality / 一致度

| Metric | C4J | C4N | Difference |
|---|---:|---:|---:|
| positive count | 5 | 5 | 0 |
| final posterior | 0.263221 | 0.258626 | +0.004595 |
| peak posterior | 0.895762 | 0.895820 | -0.000058 |
| mean posterior | 0.297315 | 0.297587 | -0.000272 |
| total surprise | 9.354887 | 9.360161 | -0.005274 |
| maximum surprise | 1.419273 | 1.419004 | +0.000269 |
| terminal candidate state | 1 | 0 | +1 |

This is a strong synthetic match on the current summary variables.

---

## 5. Why the pair is useful

The pair has nearly identical:

- outcome count;
- final evidence;
- peak evidence;
- mean evidence;
- total surprise;
- maximum surprise.

Yet the ordering differs.

In C4J, the candidate state is entered late and remains active at the end.

In C4N, the same total amount of positive evidence occurs earlier; the candidate state is entered and later exits before the end.

Thus the pair provides a concrete way to test:

> Does temporal ordering/history affect independent representation after current and aggregate evidence are closely matched?

This is more informative than comparing a persistent-change block with an obviously different outlier block.

---

## 6. Important limitation

The pair is matched under one specified HMM.

Human participants may use:

- different priors;
- different hazard assumptions;
- different likelihood models;
- different feature representations;
- non-Bayesian heuristics.

Therefore the final human stimulus set must be calibrated with participant data.

The current pair is a feasibility candidate, not a final experimental stimulus.

---

## 7. Candidate C0–C3 sequences

The generator also emits canonical feasibility candidates.

### C0 — stable

`0 0 0 0 0 0 0 0 0 0 0 0`

### C1 — one-off outlier

`0 0 0 1 0 0 0 0 0 0 0 0`

### C2 — persistent change

`0 0 0 0 1 1 1 1 1 1 1 1`

### C3 — uncertainty-rich alternation

`0 1 1 0 1 0 1 0 1 0 1 0`

These are only first-pass feasibility sequences. C1/C2 surprise matching still requires an explicit optimization step before confirmatory use.

---

## 8. Consequence for the human task

The matched-history concept is now computationally feasible.

The next human-facing prototype should:

1. map binary evidence to abstract probabilistic classification trials;
2. preserve the matched evidence structure;
3. estimate participant-specific posterior/confidence trajectories;
4. measure `R_int` and `R_sep` on independent item sets;
5. reject the pair if empirical continuous evidence is not adequately matched.

---

## 9. Reproducibility

Implementation:

`experiments/temporal_structure_experiment_a3_sequence_generator.py`

The script enumerates all length-12 binary sequences and returns the best pair under the current matching metric.

---

## 10. Current decision

**PASS for feasibility of matched-history stimulus construction.**

Still unresolved:

- empirical human calibration;
- C1/C2 immediate-surprise matching under the final task;
- reliability of `R_int/R_sep`;
- final confirmatory N.
