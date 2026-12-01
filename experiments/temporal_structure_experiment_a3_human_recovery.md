# Temporal Structure Experiment A3 — Human Design Model-Recovery Audit
## Design-specific identifiability, preliminary recovery surface, and protocol correction

> Status: synthetic method-development result
> Scope: evaluates the proposed human A3 design before participant collection.
> This document does **not** validate human `J`, `Theta_O`, or physical-time emergence.

---

## 1. Why this audit was necessary / なぜ必要だったか

The human-level A3 protocol required a design-specific recovery analysis before any confirmatory study.

The first attempt used only the original `C0–C3` conditions and a block-end categorical schema report.

That architecture proved weakly identified: the candidate `J` state was strongly collinear with continuous posterior history and continuous summary variables. Increasing participant count would not solve that conceptual overlap efficiently.

Therefore the design was revised before fixing a sample size.

---

## 2. Design correction / 設計修正

A matched-history pair was added.

### C4J — history that enters a persistent state

Posterior-like trajectory:

`[0.10, 0.20, 0.55, 0.68, 0.76, 0.55, 0.40, 0.32]`

### C4N — same value set, reordered history

Posterior-like trajectory:

`[0.10, 0.68, 0.20, 0.76, 0.55, 0.55, 0.40, 0.32]`

The two conditions approximately match:

- current/end posterior-like value
- peak value
- mean value
- value multiset

while differing in temporal ordering.

With a two-step confirmation rule, `C4J` can enter the history-dependent state whereas `C4N` normally does not.

### Interpretation

The purpose is not to prove literal psychological hysteresis.

The purpose is to create a design in which:

`current continuous evidence`

and:

`history-dependent representational organization`

are less observationally confounded.

---

## 3. Independent representation measure / 独立表象測定

A second correction was required.

A posterior/confidence report cannot itself serve as independent evidence for `J`.

The recovery simulation therefore uses a generic continuous **representation score** measured independently of the posterior estimate.

The human implementation should operationalize this through a separate representation/generalization measure, for example a multi-item context-generalization or memory-organization index.

The exact human instrument is not fixed by this simulation.

---

## 4. Synthetic participant structure / 合成参加者構造

Default design:

- original conditions `C0–C3`
- matched-history conditions `C4J/C4N`
- 6 blocks per condition
- 8 representation probes per block
- participant-specific intercepts
- participant-specific true on/off thresholds
- train/test block separation within participant
- candidate `J` rule fixed before held-out evaluation:
  - on = `0.64`
  - off = `0.34`
  - confirmation = `2`

Continuous baseline predictors include:

- current posterior-like evidence
- nonlinear posterior term
- evidence change
- surprise
- uncertainty
- event-boundary indicator
- boredom
- engagement
- attention to time

The `J` model adds only the preregistered history-dependent candidate-state term.

Participant fixed intercepts are removed by within-participant centering.

---

## 5. Decision rule / 判定規則

For every synthetic replication:

1. fit on training blocks;
2. evaluate on held-out blocks;
3. compute held-out squared-error improvement from adding `J`;
4. aggregate improvement within participant;
5. support `J` only if the participant-level 95% lower confidence bound is above zero.

This is a method-development rule, not a universal statistical law.

---

## 6. Participant-number recovery surface / 参加者数

Assumptions:

- imposed `J` effect = `0.5`
- representation noise SD = `0.8`
- missing representation measurements = `5%`
- 20 independent simulation replications per cell

| N | Support rate | Mean held-out MSE improvement | Median 95% lower bound |
|---:|---:|---:|---:|
| 24 | 0.70 | 0.011617 | 0.004008 |
| 40 | 1.00 | 0.014446 | 0.008337 |
| 60 | 1.00 | 0.012035 | 0.007284 |
| 80 | 1.00 | 0.012696 | 0.008095 |
| 100 | 1.00 | 0.012346 | 0.008132 |

### Interpretation

Under this **specific synthetic effect and noise model**, N=24 is unstable, while N>=40 recovered the imposed effect in all 20 current replications.

This is **not** a recommendation that N=40 is sufficient for a real human study.

The real effect size and measurement reliability are unknown.

---

## 7. Effect-size recovery surface / 効果量

Fixed:

- N = `60`
- noise SD = `0.8`
- missingness = `5%`
- 20 replications per cell

| Imposed J effect | Support rate | Mean held-out MSE improvement | Median 95% lower bound |
|---:|---:|---:|---:|
| 0.0 | 0.00 | -0.000035 | -0.000207 |
| 0.2 | 0.50 | 0.002127 | -0.000006 |
| 0.3 | 0.75 | 0.004123 | 0.000991 |
| 0.5 | 1.00 | 0.011768 | 0.006325 |
| 0.7 | 1.00 | 0.024363 | 0.017825 |

### Interpretation

The design does not have uniform sensitivity.

A weak independent effect can be missed even when present.

Therefore:

`non-detection != evidence of absence`

unless the empirical instrument has adequate reliability and the target effect range is justified independently.

---

## 8. Extended Null check / Null誤支持

A larger Null-only check was run at:

- N = `60`
- J effect = `0`
- noise SD = `0.8`
- missingness = `5%`
- 50 independent replications

Result:

- support rate = `0.00`
- mean held-out improvement = `-0.0000439`
- median 95% lower bound = `-0.000242`

Under this synthetic Null configuration, the fixed candidate-J term was not spuriously supported.

This does not establish a universal false-positive rate.

---

## 9. Noise / missingness robustness / 頑健性

Preliminary robustness checks at:

- N = `60`
- J effect = `0.5`
- 12 replications per cell

showed high recovery in the current synthetic design across:

- representation noise SD `0.6–1.0`
- missingness `5–15%`

Observed support rates ranged from approximately `0.92` to `1.00` in most moderate-noise cells, with one small-cell Monte Carlo surface not strictly monotonic.

Because only 12 replications were used per robustness cell, these values should be treated as **preliminary**, not as precise power estimates.

---

## 10. Main methodological result / 主結果

The strongest result is not a participant-number estimate.

It is the protocol correction:

> The original C0–C3 design alone does not cleanly identify an independent history-dependent representational variable. A matched-history manipulation and an independently measured representation index materially improve identifiability.

This is precisely why model recovery was performed before participant collection.

---

## 11. Consequence for the human protocol / Human A3への修正

The human protocol should therefore add:

1. a matched-history pair analogous to `C4J/C4N`;
2. an independent representation/generalization measure that is not merely the participant's posterior/confidence report;
3. preregistered continuous baseline predictors;
4. held-out model comparison;
5. design-specific recovery using the final empirical measurement reliability before confirmatory recruitment.

The exact sample size remains **open** until a feasibility pilot estimates the reliability/noise of the human representation measure.

---

## 12. Relation to T-F4r

The design now gives `T-F4r` a more legitimate empirical route.

If the final human instrument is demonstrably sensitive in design-matched recovery simulations, yet empirical data show:

- no independent representation-state contribution,
- no delayed persistence contribution,
- no held-out gain over continuous posterior and boundary variables,

then removal of independent temporal-Bridge `J` becomes scientifically justified.

---

## 13. Relation to psychological time

This recovery analysis targets independent representational organization first.

It does **not** yet establish:

`Theta_O -> Psi_retro`

The retrospective-time claim should be tested only after the representation/J layer is operationally identified.

This prevents subjective time from being used to define the same latent construct it is supposed to test.

---

## 14. Reproducibility

Implementation:

`experiments/temporal_structure_experiment_a3_human_recovery.py`

The script reproduces:

- N surface
- effect-size surface
- robustness surface
- extended Null check

with fixed random seeds and explicit analysis rules.

---

## 15. Current decision / 現在の判断

**PASS with protocol revision** for proceeding to feasibility-stage human task construction.

Not yet authorized:

- confirmatory recruitment,
- a fixed final N,
- empirical validation claims,
- removal or confirmation of `J`.

Next required step:

> operationalize the independent human representation/generalization measure and run a design-matched feasibility/pilot reliability analysis before final power determination.
