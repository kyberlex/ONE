#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
O.N.E. SIMONE — SIM-QA-18 RE-RUN: REFUSAL OF A SUMMONS UNDER THE CURRENT TEXT
File: simone/benchmarks/sim_qa_18_current_text.py
Author: Kyberlex <kyberlex@proton.me>
License: AGPL-3.0-or-later (Class-0 Non-Commercial)

SYNTHETIC AND UNCALIBRATED. Population shares, refusal multipliers and effect
sizes are the assumptions of sim_qa_18_summons_refusal.py, imported unchanged.

Why a re-run: the first run used rules the constitution no longer has (one
council drawn at once for six months, a standing panel of three with a
three-month mandate, a council in a node of 50). This run follows the master:
  * Art. 4.2: each seat has its own mandate, its length drawn by lot; panels of
    three are drawn per dispute, from outside, and hold no mandate, so they take
    no one from the node; a council exists from 100-200 adults (Annex: 150, and
    it is dissolved below 120).
  * Art. 4.3.1: a vacated seat is filled from the same stratum.
  * Art. 4.3.2: orientation at a first mandate, then free withdrawal; one
    deferral without a reason; care support arranged before service.
  * Art. 4.3.3: hiatus of twice the length of the mandate served.

ASSUMED, not in the master or in the Annex:
  * drawn length 3-6 months (docket Set B). Art. 4.2 leaves the range to Organic
    Law, which does not state one yet; longer ranges are a sensitivity case;
  * a person who defers or withdraws is not summoned again for 3 months;
  * 30% of would-be refusers stay after the orientation, at a first mandate only;
  * after one deferral a carer's extra refusal disappears (support arranged).

Monthly steps, 24 months of warm-up not counted, then 10 years.

Reproduce:
  python3 simone/benchmarks/sim_qa_18_current_text.py              # 200 reps
  python3 simone/benchmarks/sim_qa_18_current_text.py --reps 40    # quick
"""

import argparse
import os
import random
import statistics
from concurrent.futures import ProcessPoolExecutor

import sim_qa_18_summons_refusal as m18
from sim_qa_18_summons_refusal import (AGE, GENDER, ORIENT_RETAIN, SWEEP, ZONE,
                                       build_node, quota_list, refusal_probs, tvd)

NODES = (120, 150, 500)
SEATS = 15
WARMUP, MONTHS = 24, 120
MANDATE = (3, 6)                    # months, uniform integer (docket Set B)
LONGER = ((6, 12), (12, 18))        # sensitivity, within the 18-month ceiling
LOCK = 3                            # months before a refuser is summoned again
FAIL_LEVEL = 0.05
REPORT_R = (0.0, 0.3, 0.6, 0.9, 0.94)


def fill_seat(rng, people, eligible, cell, state, month):
    """Summon eligible adults for one seat, same stratum first, until one accepts."""
    a, g, z = cell
    order = list(eligible)
    rng.shuffle(order)
    rank = {i: 0 if (people[i]["a"], people[i]["g"], people[i]["z"]) == (a, g, z)
            else 1 if (people[i]["a"], people[i]["g"]) == (a, g) else 2 for i in order}
    order.sort(key=rank.get)        # stable: random order inside each rank
    for i in order:
        p = state["p_nocare"][i] if state["deferred"][i] else state["p"][i]
        if not state["served"][i]:
            p *= 1.0 - ORIENT_RETAIN
        if rng.random() >= p:
            state["served"][i] = True
            state["deferred"][i] = False
            return i
        state["deferred"][i] = True
        state["ask_at"][i] = month + LOCK
    return None


def run(n, r, correlated, seed, mandate):
    rng = random.Random(seed)
    people = build_node(n, rng)
    p, p_nocare = refusal_probs(people, r, correlated)
    state = {"p": p, "p_nocare": p_nocare, "ask_at": [0] * n,
             "served": [False] * n, "deferred": [False] * n}
    free_at = [0] * n
    care_pop = sum(x["care"] for x in people) / n
    first, _, _ = quota_list(rng, list(range(n)), people, SEATS)
    cells = [(people[i]["a"], people[i]["g"], people[i]["z"]) for i in first]
    seat, start, end = [None] * SEATS, [0] * SEATS, [0] * SEATS
    out = {"months": 0, "short": 0, "empty": 0, "a": [], "g": [], "z": [], "care": []}
    for m in range(WARMUP + MONTHS):
        for s in range(SEATS):
            if seat[s] is not None and m >= end[s]:
                free_at[seat[s]] = m + 2 * (m - start[s])
                seat[s] = None
        sitting = {i for i in seat if i is not None}
        for s in range(SEATS):
            if seat[s] is None:
                eligible = [i for i in range(n)
                            if free_at[i] <= m and state["ask_at"][i] <= m and i not in sitting]
                i = fill_seat(rng, people, eligible, cells[s], state, m)
                if i is not None:
                    seat[s], start[s], end[s] = i, m, m + rng.randint(*mandate)
                    sitting.add(i)
        if m < WARMUP:
            continue
        out["months"] += 1
        out["short"] += len(sitting) < SEATS
        out["empty"] += SEATS - len(sitting)
        if sitting:
            count = lambda key, size: [sum(people[i][key] == k for i in sitting) for k in range(size)]
            out["a"].append(tvd(count("a", 3), AGE))
            out["g"].append(tvd(count("g", 2), GENDER))
            out["z"].append(tvd(count("z", 3), ZONE))
            out["care"].append(sum(people[i]["care"] for i in sitting) / len(sitting) - care_pop)
    return out


def summarize(n, r, correlated, reps, seed, mandate=MANDATE, care_mult=2.5):
    m18.CARE_MULT = care_mult       # read by refusal_probs; set on every call, so worker reuse is safe
    runs = [run(n, r, correlated, seed + 7919 * k, mandate) for k in range(reps)]
    months = sum(x["months"] for x in runs)
    res = {"fail": sum(x["short"] for x in runs) / months, "empty": sum(x["empty"] for x in runs) / months}
    for key in ("a", "g", "z", "care"):
        values = [v for x in runs for v in x[key]]
        res[key] = statistics.mean(values) if values else float("nan")
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--reps", type=int, default=200)
    ap.add_argument("--seed", type=int, default=20261231)
    ap.add_argument("--workers", type=int, default=max(1, (os.cpu_count() or 2) // 2))
    a = ap.parse_args()
    with ProcessPoolExecutor(a.workers) as pool:    # same seeds, so same numbers for any worker count
        report(a, pool)


def report(a, pool):
    print("SIM-QA-18 re-run under the current text — SYNTHETIC, UNCALIBRATED MODEL OUTPUT (not empirical)")
    print(f"reps={a.reps} seed={a.seed} months={MONTHS} after {WARMUP} of warm-up; council of {SEATS}; mandate "
          f"{MANDATE[0]}-{MANDATE[1]} months per seat; hiatus 2x; lock {LOCK} months; retain={ORIENT_RETAIN:.0%}")
    for correlated in (False, True):
        jobs = {(n, r): pool.submit(summarize, n, r, correlated, a.reps, a.seed) for n in NODES for r in SWEEP}
        grid = {cell: job.result() for cell, job in jobs.items()}
        print(f"\n## {'CORRELATED (age x care load)' if correlated else 'UNIFORM'} refusal\n")
        print("### (a) Share of months with an empty seat / mean empty seats\n")
        print("| Adults | " + " | ".join(f"r={r}" for r in SWEEP) + f" | First r at {FAIL_LEVEL:.0%} |")
        print("|---|" + "---|" * (len(SWEEP) + 1))
        for n in NODES:
            hit = [r for r in SWEEP if grid[n, r]["fail"] >= FAIL_LEVEL]
            print(f"| {n} | " + " | ".join(f"{grid[n, r]['fail']:.2f} / {grid[n, r]['empty']:.2f}" for r in SWEEP)
                  + f" | {hit[0] if hit else '> 0.95'} |")
        print("\n### (b) Composition drift: TVD age / gender / zone; carer share seated minus population\n")
        print("| Adults | " + " | ".join(f"r={r}" for r in REPORT_R) + " |")
        print("|---|" + "---|" * len(REPORT_R))
        for n in NODES:
            cells = [grid[n, r] for r in REPORT_R]
            print(f"| {n} | " + " | ".join(f"{c['a']:.2f}/{c['g']:.2f}/{c['z']:.2f}; {100 * c['care']:+.0f}pp"
                                          for c in cells) + " |")
    print("\n## Sensitivity: length range of the drawn mandate, 150 adults, UNIFORM refusal\n")
    print("Share of months with an empty seat.\n")
    print("| Range (months) | " + " | ".join(f"r={r}" for r in SWEEP) + " |")
    print("|---|" + "---|" * len(SWEEP))
    for mandate in (MANDATE,) + LONGER:
        jobs = [pool.submit(summarize, 150, r, False, a.reps, a.seed, mandate) for r in SWEEP]
        row = [job.result()["fail"] for job in jobs]
        print(f"| {mandate[0]}-{mandate[1]} | " + " | ".join(f"{x:.2f}" for x in row) + " |")

    print("\n## Part-time service (Part 3 of sim_qa_18_h7_part_time.py under the current text), CORRELATED refusal\n")
    print("The reductions in refusal and in the carer multiplier are ASSUMED.\n")
    print("| Adults | Baseline r | Variant | Months with an empty seat | Carer gap |")
    print("|---|---|---|---|---|")
    variants = (("no reduction", 1.0, 2.5), ("refusal x0.75, carer mult kept", 0.75, 2.5),
                ("refusal x0.75, carer mult 1.5", 0.75, 1.5), ("refusal x0.50, carer mult 1.5", 0.5, 1.5))
    jobs = [(n, r, label, pool.submit(summarize, n, r * factor, True, a.reps, a.seed, MANDATE, care))
            for n in (150, 500) for r in (0.6, 0.9, 0.94) for label, factor, care in variants]
    for n, r, label, job in jobs:
        c = job.result()
        print(f"| {n} | {r} | {label} | {c['fail']:.2f} | {100 * c['care']:+.0f}pp |")


if __name__ == "__main__":
    main()
