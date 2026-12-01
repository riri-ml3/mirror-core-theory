# Temporal Structure Experiment A3 — Feasibility Task Specification
## Abstract probabilistic context-learning task

> Status: method-development / feasibility specification
> Scope: concrete human-task architecture after synthetic model recovery.
> Confirmatory recruitment is not yet authorized.

---

## 0. Design goal / 設計目的

The task must estimate continuous inference while independently measuring how information is organized into integrated and separated representations.

It must not define `J` from:

- posterior report,
- confidence,
- prediction error,
- event-boundary report,
- subjective time.

Those variables belong to the continuous/known baseline.

The independent representation layer is:

`R_rep = (R_int, R_sep)`

with:

- `R_int`: generalization/integration performance;
- `R_sep`: source/event-specific separation performance.

---

## 1. Environment / 課題環境

Use an abstract probabilistic classification environment.

Each trial contains an abstract object with at least two perceptual features, for example:

- shape family,
- texture/fill family.

The participant predicts one of two outcomes.

A latent context determines which feature dimension is most predictive.

### Context A

Outcome depends primarily on feature dimension A.

### Context B

Outcome depends primarily on feature dimension B or on a changed mapping.

Mappings remain probabilistic rather than perfectly deterministic so that continuous belief/confidence can be estimated.

Participants are told that the generating rule may sometimes change, but they are not told when.

---

## 2. Continuous-inference measurements / 連続推論測定

At sparse preregistered points, collect:

1. next-outcome prediction;
2. prediction confidence;
3. optional probability that the generating rule has changed;
4. optional current-rule judgment.

These measures estimate participant-specific continuous inference.

They do not constitute independent evidence for `J`.

Do not ask for all measures on every trial if doing so materially alters learning or fatigue.

---

## 3. Conditions / 条件

### C0 — Stable

The latent rule remains stable.

Purpose:

Estimate baseline learning and false transition reports.

### C1 — One-off outlier

A highly unexpected outcome occurs and the original regime resumes.

Purpose:

Separate immediate surprise from durable structural reorganization.

### C2 — Persistent change

The latent rule genuinely changes and remains changed.

Purpose:

Generate sustained evidence for a new latent context.

### C3 — Uncertainty change

Predictive uncertainty increases without a single uniquely large prediction error.

Purpose:

Separate uncertainty-driven updating from large-error-driven updating.

### C4J / C4N — Matched-history pair

Both blocks contain closely matched evidence values, duration, item count, and final/current evidence.

The temporal ordering differs.

#### C4J

Evidence supportive of a new context occurs in a temporally clustered/consecutive pattern.

#### C4N

The same or closely matched evidence is temporally interleaved so that the persistent-state criterion is not met in the synthetic recovery model.

Purpose:

Reduce confounding between current continuous evidence and history-dependent organization.

Important:

The human task does not assume that participants literally implement the synthetic on/off threshold rule.

---

## 4. Sequence generation / 系列生成

Do not hand-pick the final stimulus sequences solely by intuition.

Generate candidate sequences computationally and retain only sequences that satisfy preregistered matching tolerances.

For C4J/C4N, match as closely as possible:

- physical duration;
- trial count;
- item count;
- total evidence magnitude;
- mean evidence;
- peak evidence;
- final/current posterior-like evidence;
- average prediction difficulty.

Allow temporal ordering/history to differ.

The final sequence generator must report residual mismatches rather than silently treating the pair as perfectly matched.

---

## 5. Independent integration measure R_int

Use novel transfer/generalization probes that were not used to estimate continuous posterior belief.

Candidate implementation:

1. train on feature–outcome relations during the block;
2. present novel exemplars sharing the inferred latent rule structure;
3. ask the participant to predict/classify the novel exemplar;
4. record accuracy and confidence.

Primary outputs:

- generalization accuracy;
- calibrated confidence;
- optional probabilistic generalization score.

R_int should quantify transfer across items/events, not repeated recall of the same prediction.

---

## 6. Independent separation measure R_sep

Use source/context-specific memory probes.

Candidate implementation:

- which latent context/rule best explains a previously seen item?
- which block segment did an item belong to?
- did two items occur under the same or different context?
- event-specific detail discrimination after shared structure is controlled.

Primary outputs:

- source/context discrimination accuracy;
- confidence;
- signal-detection discrimination where appropriate.

R_sep is not assumed to be the negative of R_int.

---

## 7. Probe separation / 測定干渉の抑制

Use non-overlapping item sets where feasible.

Recommended partition:

- Set P: prediction/confidence items for continuous inference;
- Set I: novel transfer items for R_int;
- Set S: source/detail items for R_sep.

Do not repeatedly test the same memory item throughout learning.

Repeated testing may itself alter encoding and representation.

---

## 8. Event-boundary measure / 境界測定

Event-boundary reports may be collected sparsely or in a separate block.

They are baseline explanatory variables because Bayesian surprise is already known to predict event segmentation.

A boundary report alone is not evidence for independent `J`.

---

## 9. Psychological covariates / 心理共変量

At block level or sparse checkpoints collect brief measures of:

- boredom `B_bor`;
- engagement `E_eng`;
- perceived effort `F_eff`;
- attention to time `A_time`.

Do not over-probe these states during the main block.

Measurement burden can itself change engagement and time attention.

---

## 10. Subjective time / 主観時間

### Primary temporal outcome

After the block:

- retrospective duration estimate `Psi_retro`;
- passage-of-time judgment as a separate measure.

### Prospective time

Measure in a separate/counterbalanced block or with sparse probes.

Do not repeatedly ask about time during the primary learning block because that directly manipulates `A_time`.

---

## 11. Temporal-order memory / 時系列記憶

After each block, include a temporal-order reconstruction test using non-overlapping test items where possible.

Outputs may include:

- pairwise order accuracy;
- sequence reconstruction score;
- order-confidence.

This is a primary candidate outcome for delayed structural organization.

---

## 12. Delayed persistence / 遅延保持

If feasible, repeat selected tests after a preregistered delay.

Priority:

- R_int;
- R_sep;
- temporal-order reconstruction;
- context/schema recall.

A transition that appears only in immediate response but does not persist should not automatically count as durable `R_T^struct`.

---

## 13. Analysis hierarchy / 解析階層

### M_cont

Continuous inference + surprise + uncertainty + event boundary + psychological covariates.

### M_J

M_cont + candidate history-dependent representational term.

### M_J+R

M_J + delayed persistence measures.

Primary comparison:

Does the history-dependent term improve held-out prediction of independent representation outcomes `R_int/R_sep` after continuous inference and known psychological/event variables are modeled?

Secondary comparison:

Do structural-history variables improve held-out prediction of temporal-order memory or `Psi_retro`?

---

## 14. Reliability gate / 信頼性ゲート

Before final sample-size determination, estimate empirical reliability/noise for:

- R_int;
- R_sep;
- posterior/confidence reports;
- temporal-order memory;
- Psi_retro.

Recommended reliability checks:

- split-half or parallel-form reliability using non-overlapping item sets;
- item-level uncertainty intervals;
- delayed consistency where conceptually appropriate;
- participant-level missingness and lapse rates.

Do not rely on a single omnibus reliability coefficient when the measures reflect different processes.

---

## 15. Pilot decision rules / パイロット判定

Proceed to confirmatory design only if:

1. participants understand the probabilistic task;
2. continuous posterior/confidence measures vary meaningfully across C0–C4;
3. C4J/C4N achieve the intended evidence matching within preregistered tolerances;
4. R_int and R_sep have sufficient reliability for design-matched model recovery;
5. simulation using the observed noise/missingness can recover the preregistered smallest effect of theoretical interest with acceptable false-support behavior.

If these conditions fail, revise the task rather than increasing N by default.

---

## 16. Current sample-size status

No final confirmatory N is set.

Current synthetic recovery surfaces indicate that under one moderate-effect model, N>=40 can be sufficient, but this is not transferable to humans until empirical representation reliability is known.

The feasibility study exists to estimate that missing quantity.

---

## 17. Literature boundary

Relevant comparison anchors:

- Kumar M, Goldstein A, Michelmann S, et al. Bayesian Surprise Predicts Human Event Segmentation in Story Listening. Cognitive Science. 2023;47(10):e13343. DOI: 10.1111/cogs.13343.
- Boeltzig M, Siestrup S, Bramão I, Schubotz RI. To update or to separate: Neural signatures and consequences of latent cause inference in episodic memory. NeuroImage. 2026;332:121898. DOI: 10.1016/j.neuroimage.2026.121898.
- Liu Z, Johansson M, Bramão I. Episodic events are flexibly encoded in both integrated and separated neural representations. Nature Communications. 2026;17:752. DOI: 10.1038/s41467-026-68473-6.
- Yue WWY, Liu J, Yao Z, et al. Retrospective duration judgments of naturalistic events depend on memories of event boundaries. Psychonomic Bulletin & Review. 2026;33:33. DOI: 10.3758/s13423-025-02833-z.

These works constrain the design and motivate competing explanations. They do not validate `J` or `Theta_O`.

---

## 18. Next implementation task

Build a sequence generator that produces C0–C4 candidate stimulus sequences and quantitatively audits:

- posterior/evidence matching;
- final-evidence matching for C4J/C4N;
- surprise differences;
- uncertainty differences;
- event-boundary proxy differences.

Only after this sequence-level audit should a human-facing task prototype be implemented.


---

## 19. Sequence-generation status / 系列生成の現状

A concrete length-12 matched-history pair has now been found in a simple two-state Bayesian/HMM stimulus-design model.

Files:

- `experiments/temporal_structure_experiment_a3_sequence_generator.py`
- `experiments/temporal_structure_experiment_a3_sequence_generator.md`

Current best pair:

- C4J: `0 1 0 0 0 1 0 1 1 1 0 0`
- C4N: `1 1 1 0 0 0 0 0 1 0 0 1`

The pair has the same positive-outcome count and nearly matched final posterior, peak posterior, mean posterior, total surprise, and maximum surprise, while differing in terminal candidate history state.

This passes the feasibility test for constructing a history-matched manipulation.

The pair remains provisional until human calibration verifies that participant-specific continuous evidence is adequately matched.
