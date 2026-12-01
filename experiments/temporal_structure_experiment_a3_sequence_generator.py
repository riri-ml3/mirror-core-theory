#!/usr/bin/env python3
"""A3 feasibility sequence generator.

Enumerates binary outcome sequences under a simple two-context hidden-state
filter and searches for a matched-history pair with:

- equal sequence length,
- equal number of positive outcomes,
- nearly matched final posterior-like evidence,
- nearly matched peak/mean posterior-like evidence,
- nearly matched total/max surprise,
- different terminal candidate history-dependent state.

This is a stimulus-design tool, not a claim that the human cognitive mechanism
is the same as this HMM or hysteresis rule.
"""

from __future__ import annotations

import argparse
import itertools
import json
import math

import numpy as np
from scipy.spatial.distance import cdist


DEFAULT = {
    "p_A": 0.2,
    "p_B": 0.8,
    "hazard": 0.05,
    "q0": 0.08,
    "length": 12,
    "j_on": 0.64,
    "j_off": 0.34,
    "j_confirm": 2,
}


def filter_sequence(seq, p_A=0.2, p_B=0.8, hazard=0.05, q0=0.08):
    q = q0
    posterior = []
    surprise = []

    for y in seq:
        q_pred = (1 - hazard) * q + hazard * (1 - q)

        prob_y_given_B = p_B if y == 1 else 1 - p_B
        prob_y_given_A = p_A if y == 1 else 1 - p_A

        predictive_prob = (
            q_pred * prob_y_given_B
            + (1 - q_pred) * prob_y_given_A
        )
        surprise.append(-math.log(predictive_prob))

        numerator = q_pred * prob_y_given_B
        denominator = numerator + (1 - q_pred) * prob_y_given_A
        q = numerator / denominator
        posterior.append(q)

    return np.array(posterior), np.array(surprise)


def hysteresis(q, on=0.64, off=0.34, confirm=2):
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


def metrics(seq, cfg):
    q, surprise = filter_sequence(
        seq,
        p_A=cfg["p_A"],
        p_B=cfg["p_B"],
        hazard=cfg["hazard"],
        q0=cfg["q0"],
    )
    z = hysteresis(
        q,
        on=cfg["j_on"],
        off=cfg["j_off"],
        confirm=cfg["j_confirm"],
    )

    return {
        "sequence": list(seq),
        "positive_count": int(sum(seq)),
        "posterior": q.tolist(),
        "candidate_state": z.tolist(),
        "j_end": int(z[-1]),
        "j_fraction": float(z.mean()),
        "q_end": float(q[-1]),
        "q_peak": float(q.max()),
        "q_mean": float(q.mean()),
        "surprise_sum": float(surprise.sum()),
        "surprise_max": float(surprise.max()),
    }


def best_matched_pair(all_rows, length):
    candidates = []

    for count in range(length + 1):
        j_rows = [
            row for row in all_rows
            if row["positive_count"] == count and row["j_end"] == 1
        ]
        n_rows = [
            row for row in all_rows
            if row["positive_count"] == count and row["j_end"] == 0
        ]

        if not j_rows or not n_rows:
            continue

        a = np.array([
            [
                row["q_end"],
                row["q_peak"],
                row["q_mean"],
                row["surprise_sum"] / length,
                row["surprise_max"],
            ]
            for row in j_rows
        ])
        b = np.array([
            [
                row["q_end"],
                row["q_peak"],
                row["q_mean"],
                row["surprise_sum"] / length,
                row["surprise_max"],
            ]
            for row in n_rows
        ])

        pooled = np.vstack([a, b])
        scale = pooled.std(axis=0) + 1e-9
        distance = cdist(a / scale, b / scale)
        i, j = np.unravel_index(np.argmin(distance), distance.shape)

        candidates.append(
            {
                "distance": float(distance[i, j]),
                "C4J": j_rows[i],
                "C4N": n_rows[j],
            }
        )

    return min(candidates, key=lambda row: row["distance"])


def canonical_conditions(cfg):
    length = cfg["length"]

    c0 = tuple([0] * length)
    c1 = tuple([0, 0, 0, 1] + [0] * (length - 4))
    c2 = tuple([0, 0, 0, 0] + [1] * (length - 4))

    # A deliberately uncertainty-rich alternating candidate.
    c3 = tuple([0, 1, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0])

    return {
        "C0": metrics(c0, cfg),
        "C1": metrics(c1, cfg),
        "C2": metrics(c2, cfg),
        "C3": metrics(c3, cfg),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default=None)
    args = parser.parse_args()

    cfg = dict(DEFAULT)
    all_rows = [
        metrics(seq, cfg)
        for seq in itertools.product([0, 1], repeat=cfg["length"])
    ]

    matched = best_matched_pair(all_rows, cfg["length"])
    payload = {
        "status": "stimulus-design search; not a human cognitive model",
        "config": cfg,
        "canonical_conditions": canonical_conditions(cfg),
        "matched_history_pair": matched,
    }

    text = json.dumps(payload, indent=2, ensure_ascii=False)

    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(text + "\n")

    print(text)


if __name__ == "__main__":
    main()
