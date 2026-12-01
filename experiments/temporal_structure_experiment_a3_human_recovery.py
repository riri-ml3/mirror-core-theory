#!/usr/bin/env python3
"""Human A3 design-specific model-recovery simulation.

Purpose
-------
Test whether a human-level A3 design can distinguish a smooth continuous
inference process from an additional history-dependent representational state.

This is a method-development simulation. It does NOT validate human J, Theta_O,
or any physical-time-emergence claim.

Key design correction
---------------------
The original C0-C3 conditions alone can leave J highly collinear with continuous
posterior history. This script therefore adds a matched-history pair:

- C4J: the same set of posterior-like values is ordered so that two high values
  occur consecutively and the candidate hysteretic state is entered.
- C4N: the same set of values is reordered so that the high values are separated
  and the candidate state is not entered.

The current q endpoint, q peak, and q mean are therefore approximately matched
while temporal ordering differs.

Analysis
--------
A continuous representational outcome is generated at probe points. The baseline
model uses smooth continuous inference, prediction-error/uncertainty,
event-boundary, boredom, engagement, and time-attention predictors.
The J model adds one preregistered hysteretic-state feature.

Participant fixed intercepts are removed by within-participant centering.
Models are evaluated on held-out blocks. Support requires the participant-level
95% CI of held-out squared-error improvement to lie above zero.
"""

from __future__ import annotations

import argparse
import json
import math

import numpy as np
import pandas as pd
from scipy import stats
from scipy.special import expit, logit


TEMPLATES = {
    "C0": np.array([0.08, 0.09, 0.10, 0.09, 0.10, 0.09, 0.08, 0.09]),
    "C1": np.array([0.08, 0.10, 0.13, 0.78, 0.18, 0.11, 0.09, 0.08]),
    "C2": np.array([0.08, 0.12, 0.30, 0.65, 0.82, 0.68, 0.55, 0.48]),
    "C3": np.array([0.10, 0.16, 0.25, 0.38, 0.48, 0.50, 0.44, 0.36]),
    # Same value multiset, different temporal order.
    "C4J": np.array([0.10, 0.20, 0.55, 0.68, 0.76, 0.55, 0.40, 0.32]),
    "C4N": np.array([0.10, 0.68, 0.20, 0.76, 0.55, 0.55, 0.40, 0.32]),
}

CANDIDATE_J = (0.64, 0.34, 2)  # on, off, confirmation count


def hysteresis(q, on, off, confirm=2):
    state = 0
    on_run = 0
    off_run = 0
    z = np.zeros(len(q), dtype=int)

    for i, value in enumerate(q):
        if state == 0:
            on_run = on_run + 1 if value >= on else 0
            if on_run >= confirm:
                state = 1
                off_run = 0
        else:
            off_run = off_run + 1 if value <= off else 0
            if off_run >= confirm:
                state = 0
                on_run = 0
        z[i] = state
    return z


def simulate(
    seed,
    n_participants=60,
    j_effect=0.5,
    noise_sd=0.8,
    missing=0.05,
    blocks_per_condition=6,
):
    rng = np.random.default_rng(seed)
    rows = []

    for pid in range(n_participants):
        participant_intercept = rng.normal(0, 0.6)
        true_on = np.clip(rng.normal(0.64, 0.035), 0.56, 0.72)
        true_off = np.clip(rng.normal(0.34, 0.04), 0.20, 0.48)
        engagement_trait = rng.normal(0, 0.25)

        for condition, base in TEMPLATES.items():
            for block in range(blocks_per_condition):
                q_noise = 0.08 if condition.startswith("C4") else 0.15
                q = expit(
                    logit(base)
                    + rng.normal(0, q_noise, len(base))
                    + rng.normal(0, 0.05)
                )

                true_j = hysteresis(q, true_on, true_off, 2)
                candidate_j = hysteresis(q, *CANDIDATE_J)

                lq = logit(np.clip(q, 1e-5, 1 - 1e-5))
                dq = np.r_[0.0, np.diff(q)]
                surprise = np.abs(np.r_[0.0, np.diff(lq)])
                uncertainty = 4 * q * (1 - q)

                boundary_prob = expit(-2.1 + 1.0 * surprise + 0.45 * uncertainty)
                boundary = rng.binomial(1, boundary_prob)

                key = condition if condition in {"C0", "C1", "C2", "C3"} else "C2"
                boredom_mean = {"C0": 0.65, "C1": 0.45, "C2": 0.32, "C3": 0.48}[key]
                engagement_mean = {
                    "C0": 0.35,
                    "C1": 0.52,
                    "C2": 0.68,
                    "C3": 0.52,
                }[key]

                boredom = np.clip(rng.normal(boredom_mean, 0.12), 0, 1)
                engagement = np.clip(
                    rng.normal(engagement_mean + 0.08 * engagement_trait, 0.12),
                    0,
                    1,
                )
                time_attention = np.clip(
                    rng.normal(0.42 + 0.55 * boredom - 0.35 * engagement, 0.10),
                    0,
                    1,
                )

                for t in range(len(q)):
                    # Generic independent representation score.
                    # Human operationalization must be external to the posterior
                    # estimate itself (e.g. a representation/generalization index).
                    mu = (
                        participant_intercept
                        + 0.85 * lq[t]
                        + 0.18 * (lq[t] ** 2)
                        + 0.25 * dq[t]
                        + 0.18 * boundary[t]
                        + 0.12 * engagement
                        - 0.08 * boredom
                        + j_effect * true_j[t]
                    )
                    representation = mu + rng.normal(0, noise_sd)

                    if rng.random() < missing:
                        representation = np.nan

                    rows.append(
                        {
                            "pid": pid,
                            "condition": condition,
                            "block": block,
                            "t": t,
                            "q": q[t],
                            "lq": lq[t],
                            "dq": dq[t],
                            "surprise": surprise[t],
                            "uncertainty": uncertainty[t],
                            "boundary": boundary[t],
                            "boredom": boredom,
                            "engagement": engagement,
                            "time_attention": time_attention,
                            "true_j": true_j[t],
                            "candidate_j": candidate_j[t],
                            "representation": representation,
                        }
                    )

    return pd.DataFrame(rows)


def split_blocks(df, seed, train_fraction=0.67):
    rng = np.random.default_rng(seed)
    train = np.zeros(len(df), dtype=bool)

    for (_, _), indices in df.groupby(["pid", "condition"]).groups.items():
        indices = list(indices)
        blocks = sorted(df.loc[indices, "block"].unique())
        rng.shuffle(blocks)
        n_train = max(1, int(round(len(blocks) * train_fraction)))
        train_blocks = set(blocks[:n_train])
        train[indices] = df.loc[indices, "block"].isin(train_blocks).to_numpy()

    return train


def within_ridge(train, test, include_j=False, alpha=2.0):
    cols = [
        "lq",
        "dq",
        "surprise",
        "uncertainty",
        "boundary",
        "boredom",
        "engagement",
        "time_attention",
    ]

    train = train.copy()
    test = test.copy()
    train["lq2"] = train["lq"] ** 2
    test["lq2"] = test["lq"] ** 2
    cols.insert(1, "lq2")

    if include_j:
        cols.append("candidate_j")

    x_train = train[cols].to_numpy()
    x_test = test[cols].to_numpy()

    x_means = train[cols + ["pid"]].groupby("pid")[cols].mean()
    y_means = train[["pid", "representation"]].groupby("pid").mean()["representation"]

    a = x_train - x_means.loc[train["pid"].to_numpy()].to_numpy()
    b = train["representation"].to_numpy() - y_means.loc[
        train["pid"].to_numpy()
    ].to_numpy()

    beta = np.linalg.solve(
        a.T @ a + alpha * np.eye(a.shape[1]),
        a.T @ b,
    )

    prediction = y_means.loc[test["pid"].to_numpy()].to_numpy() + (
        x_test - x_means.loc[test["pid"].to_numpy()].to_numpy()
    ) @ beta

    return prediction


def evaluate(df, seed):
    train_mask = split_blocks(df, seed)
    train = df[train_mask & df["representation"].notna()].reset_index(drop=True)
    test = df[(~train_mask) & df["representation"].notna()].reset_index(drop=True)

    pred_cont = within_ridge(train, test, include_j=False)
    pred_j = within_ridge(train, test, include_j=True)

    err_cont = (test["representation"].to_numpy() - pred_cont) ** 2
    err_j = (test["representation"].to_numpy() - pred_j) ** 2

    scored = test[["pid"]].copy()
    scored["improvement"] = err_cont - err_j
    per_participant = scored.groupby("pid")["improvement"].mean()

    n = len(per_participant)
    mean_improvement = per_participant.mean()
    se = per_participant.std(ddof=1) / math.sqrt(n)
    low95 = mean_improvement - stats.t.ppf(0.975, n - 1) * se

    return {
        "mean_heldout_mse_improvement": float(mean_improvement),
        "participant_level_95_low": float(low95),
        "supported_95": bool(low95 > 0),
    }


def scenario(
    n_participants,
    j_effect,
    noise_sd=0.8,
    missing=0.05,
    replications=20,
    base_seed=50000,
):
    rows = []
    for r in range(replications):
        df = simulate(
            seed=base_seed + r,
            n_participants=n_participants,
            j_effect=j_effect,
            noise_sd=noise_sd,
            missing=missing,
        )
        rows.append(evaluate(df, seed=base_seed + 500 + r))

    return {
        "n_participants": n_participants,
        "j_effect": j_effect,
        "noise_sd": noise_sd,
        "missing": missing,
        "replications": replications,
        "support_rate": float(np.mean([x["supported_95"] for x in rows])),
        "mean_improvement": float(
            np.mean([x["mean_heldout_mse_improvement"] for x in rows])
        ),
        "median_low95": float(
            np.median([x["participant_level_95_low"] for x in rows])
        ),
    }


def run_default():
    n_surface = [
        scenario(n, 0.5, 0.8, 0.05, 20, 50000 + n * 10)
        for n in [24, 40, 60, 80, 100]
    ]

    effect_surface = [
        scenario(60, effect, 0.8, 0.05, 20, 60000 + int(effect * 1000))
        for effect in [0.0, 0.2, 0.3, 0.5, 0.7]
    ]

    robustness = [
        scenario(
            60,
            0.5,
            noise,
            missing,
            12,
            70000 + int(noise * 1000) + int(missing * 100),
        )
        for noise in [0.6, 0.8, 1.0]
        for missing in [0.05, 0.15]
    ]

    null_extended = scenario(60, 0.0, 0.8, 0.05, 50, 80000)

    return {
        "status": (
            "design-specific synthetic recovery study; not empirical validation"
        ),
        "candidate_J_rule": {
            "on": CANDIDATE_J[0],
            "off": CANDIDATE_J[1],
            "confirm": CANDIDATE_J[2],
        },
        "n_surface": n_surface,
        "effect_surface": effect_surface,
        "robustness_surface": robustness,
        "null_extended": null_extended,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default=None)
    args = parser.parse_args()

    payload = run_default()
    text = json.dumps(payload, indent=2, ensure_ascii=False)

    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(text + "\n")

    print(text)


if __name__ == "__main__":
    main()
