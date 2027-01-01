# SIM-QA-18 — Refusal of a Summons, Re-Run Under the Current Text: Results

**Constitution:** text of 2026-12-28, sha256 `1bc9296b5b31`; articles 4.2 `c4313c4b`, 4.3 `5e237951`.

**Docket:** `SIM-QA-18` ([`oasis/sim_resolutions_qa.md`](../../../oasis/sim_resolutions_qa.md))
**Script:** [`simone/benchmarks/sim_qa_18_current_text.py`](../sim_qa_18_current_text.py) (Python 3 standard library only)
**Author persona:** Kyberlex (`kyberlex@proton.me`) | **License:** AGPL-3.0-or-later
**Date:** 2026-12-31. **Supersedes:** [`sim_qa_18_summons_refusal_results.md`](sim_qa_18_summons_refusal_results.md) and Part 3 of [`sim_qa_18_h7_part_time_results.md`](sim_qa_18_h7_part_time_results.md).

> [!WARNING]
> **Synthetic and uncalibrated.** Carer prevalence, refusal multipliers, the 30% who stay after orientation, the effect of care support, the 3-month pause after a refusal and the 3-6 month range of the drawn mandate are assumptions. The numbers compare rules; they do not predict a real node.

## Why It Was Run Again

The first run used one council drawn at once for six months, a standing mediation panel with a three-month mandate, and councils in nodes of 50. The master text now gives each seat its own mandate, with a length drawn by lot (Art. 4.2), draws panels for one dispute from outside the node, and allows a council only from a threshold of 100 to 200 adults (Annex OL-10: 150, dissolved below 120). It also provides orientation, one free deferral, care support before service (Art. 4.3.2) and alternates of the same stratum (Art. 4.3.1).

## Reproduce

```bash
python3 simone/benchmarks/sim_qa_18_current_text.py --reps 200 --seed 20261231
```

A few minutes on five processes; the numbers do not depend on the number of processes.

## Findings

1. **A council of 150 adults stays full up to 80% refusal** (uniform refusal). At 90% it has an empty seat in 20% of months, at 95% in 76%. At the dissolution point of 120 adults the figures are 2% at 80% refusal and 55% at 90%. At 500 adults no seat stays empty in the sweep.
2. **Carers lose 2 to 5 points of seat share** when refusal follows age and care load (they are about 20% of adults). In the first run they lost about 18 points where refusers were simply replaced, and about 2 where all three draft remedies applied; those remedies are now in the text.
3. **High refusal still distorts who sits.** At 150 adults and 90% uniform refusal the drift from the population is 0.13 by age, 0.09 by gender and 0.14 by zone, against 0.03, 0.03 and 0.02 without refusal.
4. **Longer mandates make seats easier to fill.** With a 6-12 month range the 150-adult council stays full at 90% refusal, because fewer people are needed each year. The model does not count the cost of longer service, which may raise refusal.
5. In the correlated case individual refusal is capped at 0.99 and a carer's extra refusal ends after one deferral, so real refusal is below the nominal rate at the top of the sweep. Those columns are not comparable with the uniform ones.
6. A faction that always accepts is not studied here. The analytic table of the first run (a 5% faction holds 47% of seats at 94% refusal) does not depend on the changed rules and still stands.

## Output

SIM-QA-18 re-run under the current text — SYNTHETIC, UNCALIBRATED MODEL OUTPUT (not empirical)
reps=200 seed=20261231 months=120 after 24 of warm-up; council of 15; mandate 3-6 months per seat; hiatus 2x; lock 3 months; retain=30%

### UNIFORM refusal

#### (a) Share of months with an empty seat / mean empty seats

| Adults | r=0.0 | r=0.1 | r=0.2 | r=0.3 | r=0.4 | r=0.5 | r=0.6 | r=0.7 | r=0.8 | r=0.9 | r=0.94 | r=0.95 | First r at 5% |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 120 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | 0.02 / 0.03 | 0.55 / 1.97 | 0.88 / 5.31 | 0.91 / 6.38 | 0.9 |
| 150 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | 0.20 / 0.55 | 0.66 / 3.02 | 0.76 / 4.19 | 0.9 |
| 500 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | > 0.95 |

#### (b) Composition drift: TVD age / gender / zone; carer share seated minus population

| Adults | r=0.0 | r=0.3 | r=0.6 | r=0.9 | r=0.94 |
|---|---|---|---|---|---|
| 120 | 0.03/0.03/0.05; -0pp | 0.03/0.03/0.07; -0pp | 0.05/0.04/0.11; -0pp | 0.14/0.10/0.15; +0pp | 0.18/0.13/0.18; +0pp |
| 150 | 0.03/0.03/0.02; +1pp | 0.03/0.03/0.04; +1pp | 0.04/0.03/0.09; +1pp | 0.13/0.09/0.14; -0pp | 0.16/0.11/0.16; +0pp |
| 500 | 0.03/0.03/0.00; +0pp | 0.03/0.03/0.00; +0pp | 0.03/0.03/0.00; +0pp | 0.03/0.03/0.05; +0pp | 0.04/0.03/0.08; +0pp |

### CORRELATED (age x care load) refusal

#### (a) Share of months with an empty seat / mean empty seats

| Adults | r=0.0 | r=0.1 | r=0.2 | r=0.3 | r=0.4 | r=0.5 | r=0.6 | r=0.7 | r=0.8 | r=0.9 | r=0.94 | r=0.95 | First r at 5% |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 120 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.01 | 0.01 / 0.01 | > 0.95 |
| 150 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | > 0.95 |
| 500 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | > 0.95 |

#### (b) Composition drift: TVD age / gender / zone; carer share seated minus population

| Adults | r=0.0 | r=0.3 | r=0.6 | r=0.9 | r=0.94 |
|---|---|---|---|---|---|
| 120 | 0.03/0.03/0.05; -0pp | 0.03/0.03/0.07; -3pp | 0.04/0.04/0.09; -4pp | 0.11/0.06/0.12; -2pp | 0.14/0.06/0.12; -2pp |
| 150 | 0.03/0.03/0.02; +1pp | 0.03/0.03/0.04; -2pp | 0.03/0.03/0.07; -3pp | 0.07/0.05/0.11; -2pp | 0.09/0.05/0.11; -2pp |
| 500 | 0.03/0.03/0.00; +0pp | 0.03/0.03/0.00; -3pp | 0.03/0.03/0.00; -5pp | 0.03/0.03/0.01; -3pp | 0.03/0.03/0.02; -3pp |

### Sensitivity: length range of the drawn mandate, 150 adults, UNIFORM refusal

Share of months with an empty seat.

| Range (months) | r=0.0 | r=0.1 | r=0.2 | r=0.3 | r=0.4 | r=0.5 | r=0.6 | r=0.7 | r=0.8 | r=0.9 | r=0.94 | r=0.95 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3-6 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.20 | 0.66 | 0.76 |
| 6-12 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.07 | 0.13 |
| 12-18 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

### Part-time service (Part 3 of sim_qa_18_h7_part_time.py under the current text), CORRELATED refusal

The reductions in refusal and in the carer multiplier are ASSUMED.

| Adults | Baseline r | Variant | Months with an empty seat | Carer gap |
|---|---|---|---|---|
| 150 | 0.6 | no reduction | 0.00 | -3pp |
| 150 | 0.6 | refusal x0.75, carer mult kept | 0.00 | -3pp |
| 150 | 0.6 | refusal x0.75, carer mult 1.5 | 0.00 | -1pp |
| 150 | 0.6 | refusal x0.50, carer mult 1.5 | 0.00 | -0pp |
| 150 | 0.9 | no reduction | 0.00 | -2pp |
| 150 | 0.9 | refusal x0.75, carer mult kept | 0.00 | -3pp |
| 150 | 0.9 | refusal x0.75, carer mult 1.5 | 0.00 | -2pp |
| 150 | 0.9 | refusal x0.50, carer mult 1.5 | 0.00 | -1pp |
| 150 | 0.94 | no reduction | 0.00 | -2pp |
| 150 | 0.94 | refusal x0.75, carer mult kept | 0.00 | -3pp |
| 150 | 0.94 | refusal x0.75, carer mult 1.5 | 0.00 | -2pp |
| 150 | 0.94 | refusal x0.50, carer mult 1.5 | 0.00 | -1pp |
| 500 | 0.6 | no reduction | 0.00 | -5pp |
| 500 | 0.6 | refusal x0.75, carer mult kept | 0.00 | -5pp |
| 500 | 0.6 | refusal x0.75, carer mult 1.5 | 0.00 | -2pp |
| 500 | 0.6 | refusal x0.50, carer mult 1.5 | 0.00 | -1pp |
| 500 | 0.9 | no reduction | 0.00 | -3pp |
| 500 | 0.9 | refusal x0.75, carer mult kept | 0.00 | -5pp |
| 500 | 0.9 | refusal x0.75, carer mult 1.5 | 0.00 | -3pp |
| 500 | 0.9 | refusal x0.50, carer mult 1.5 | 0.00 | -2pp |
| 500 | 0.94 | no reduction | 0.00 | -3pp |
| 500 | 0.94 | refusal x0.75, carer mult kept | 0.00 | -5pp |
| 500 | 0.94 | refusal x0.75, carer mult 1.5 | 0.00 | -3pp |
| 500 | 0.94 | refusal x0.50, carer mult 1.5 | 0.00 | -2pp |
