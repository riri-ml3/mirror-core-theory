# Temporal Structure Experiment A3 — Independent Representation Measure
## Behavioral operationalization for integration and separation

> Status: feasibility-stage measurement specification
> Scope: operationalizes an independent representation layer for human A3.
> This document does not define `J` by the same posterior/confidence reports used to estimate continuous inference.

---

## 0. Measurement problem / 測定上の問題

Human A3 requires evidence from a level that is not identical to the continuous posterior estimate.

The following are therefore insufficient by themselves as independent evidence for `J`:

- probability-of-change report
- prediction confidence
- prediction error
- event-boundary button press
- subjective duration judgment

These may all be consequences of continuous inference and are included in the baseline model.

The independent representation measure must instead test how information is **organized and generalized in memory/representation**.

---

## 1. Do not use a single integration–separation axis

Recent evidence indicates that integrated and separated episodic representations can coexist and support different mnemonic functions.

Therefore do not define:

`integration high -> separation low`

as a required one-dimensional trade-off.

Representational state should initially be treated as at least two-dimensional:

`R_rep = (R_int, R_sep)`

where:

- `R_int`: integration/generalization index
- `R_sep`: separation/source-specificity index

Both may be high simultaneously.

---

## 2. R_int — integration/generalization index

Purpose:

Measure whether information from distinct but related observations has been organized into a structure that supports inference across items/events that were not directly paired.

Candidate behavioral implementation:

1. participants encounter partially overlapping item/context relations;
2. some relations are directly experienced;
3. later probes require inference/generalization across the overlap;
4. accuracy and confidence are recorded.

Examples of usable outcomes:

- indirect association inference accuracy
- generalization to a novel item drawn from the inferred context
- probability assigned to a novel item being governed by the inferred latent rule

Important boundary:

The item used for the representation test should not be the same item used to estimate the continuous posterior trajectory.

---

## 3. R_sep — separation/source-specificity index

Purpose:

Measure whether event-specific or context-specific information remains distinguishable rather than being fully merged.

Candidate behavioral implementation:

- source/context memory: which episode/context contained an item?
- discrimination between highly overlapping episodes
- memory for event-specific details after shared structure is controlled
- confidence in source/context assignment

Candidate outcomes:

- source accuracy
- signal-detection discrimination where applicable
- calibrated source confidence
- event-specific detail accuracy

---

## 4. Why both dimensions are required

A participant may:

- integrate shared structure successfully, giving high `R_int`;
- simultaneously preserve event-specific detail, giving high `R_sep`.

Therefore the first A3 analysis should compare a vector:

`R_rep = (R_int, R_sep)`

rather than forcing:

`R_int - R_sep`

into one scalar.

A scalar summary may be explored later only if empirical covariance supports it.

---

## 5. Matched-history manipulation / 履歴一致条件

The model-recovery audit showed that the original C0–C3 design does not optimally identify a history-dependent representational variable.

Add a matched-history pair analogous to:

### C4J

A sequence in which high model-change evidence occurs consecutively and can support a persistent representational reorganization.

### C4N

The same or closely matched evidence values are temporally reordered so that the same current/end posterior and similar evidence summary are obtained without the same history-dependent organization.

Design target:

- match current posterior-like evidence;
- match total/mean evidence as closely as possible;
- match physical duration;
- match item count;
- match overall information exposure;
- differ primarily in temporal ordering/history.

This manipulation is a methodological device for identifiability. It is not itself proof that the mind uses the synthetic hysteresis rule.

---

## 6. Probe timing / 測定タイミング

Repeated representation testing can alter encoding.

Therefore use non-overlapping probe materials and sparse preregistered probe points.

Preferred structure:

- continuous prediction/confidence probes during learning on one item subset;
- representation/generalization probes on a separate non-overlapping item subset;
- source/separation tests after the block and/or after a delay.

This reduces circular measurement and repeated-testing contamination.

---

## 7. Primary A3 representational hypotheses

### H1-int

After continuous posterior, surprise, uncertainty, and boundary variables are controlled, history condition predicts held-out `R_int`.

### H1-sep

After the same controls, history condition predicts held-out `R_sep`.

### H1-J

A candidate independent `J` is retained only if a history-dependent term improves held-out prediction of at least one independent representation dimension and the result replicates across task variants or delayed measurement.

No requirement is imposed that both `R_int` and `R_sep` move in opposite directions.

---

## 8. Relation to persistence R_T

Delayed testing is especially useful because the theory distinguishes:

- immediate update,
- representational reorganization,
- persistence.

A putative transition that appears only in an immediate report but disappears under delayed representation/source tests should not automatically count as durable `R_T^struct`.

Recommended delayed outcomes:

- indirect/generalization memory
- source/context discrimination
- temporal-order reconstruction

---

## 9. Relation to psychological time

`R_int` and `R_sep` are not subjective-time measures.

They are used to identify the representation layer first.

Only after representational effects are identified should the analysis ask whether structural-history variables add predictive value for:

`Psi_retro`

beyond:

- physical duration
- remembered event boundaries
- memory strength
- boredom
- engagement
- attention to time

This prevents `Psi_retro` from both defining and validating the same latent construct.

---

## 10. Pilot reliability gate / パイロット信頼性ゲート

Before final power analysis, estimate reliability for:

- `R_int`
- `R_sep`
- posterior/confidence reports
- temporal-order memory
- retrospective duration

The final confirmatory N must be based on design-matched recovery using the observed reliability/noise distribution.

The current synthetic N surfaces are feasibility references only.

---

## 11. Falsification relevance

If reliable independent representation measures show no history-dependent residual after continuous inference and event-boundary predictors are modeled, this counts directly toward `T-F4r`.

If only posterior/confidence reports show a transition while independent representation measures do not, do not retain `J` on that basis alone.

---

## 12. Literature anchors

Comparison literature:

- Liu Z, Johansson M, Bramão I. Episodic events are flexibly encoded in both integrated and separated neural representations. Nature Communications. 2026;17:752. DOI: 10.1038/s41467-026-68473-6.
- Boeltzig M, Siestrup S, Bramão I, Schubotz RI. To update or to separate: Neural signatures and consequences of latent cause inference in episodic memory. NeuroImage. 2026;332:121898. DOI: 10.1016/j.neuroimage.2026.121898.

These studies motivate the separation of updating, integration, and representation separation. They do not validate Temporal Structure `J`.

---

## 13. Current decision

The first human A3 feasibility task should operationalize representation as at least:

`R_rep = (R_int, R_sep)`

and include a matched-history manipulation.

A single binary context-change report is retained as a useful behavioral observation but is no longer sufficient as the primary independent representation measure.
