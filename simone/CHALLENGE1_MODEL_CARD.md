# Challenge 1 model card: free-rider threshold

**Status:** internal run, synthetic and uncalibrated, not externally reviewed (Task 8.0 of `TODO.md`).
**Code:** `src/reciprocity_abm.jl`, `src/layer3_reciprocity_ladder.jl`, `examples/run_free_rider_threshold.jl`, `test/test_reciprocity.jl`.
**Results:** `benchmarks/results/challenge1_free_rider_threshold_results.md`.

## Question

At what share of persistent free riders among the able adults does Tier 1 fail, with and without the measures of Constitution Art. 5.2.2?

## Definitions

- **Free rider:** an able adult who does not work shifts unless a ladder measure brings them back. The share is set directly and swept from 0 to 1. It is not derived from HEXACO-H: the rule `H < 2.0` of `simone-specs.md` gives about 3% under the spec's own distribution, far below the 10% to 35% seen in experiments (`data/calibration_sources.md` §6).
- **Collapse:** two signals are recorded, and the choice between them is left open.
  - *Floor breach:* the reserve falls below 30 days of rations (Art. 6.1.2).
  - *Ration cut:* Tier 1 is served below 100%, the same fraction for everyone. Art. 1.3.5 shares a certified shortage in proportion to need, after transfers and a bounded draw on recoverable resources; here needs are equal and those two steps are left out (model simplification).
- **Critical share:** smallest share at which at least half of the seeds show the signal within the horizon.

## Model in short

- 300 people, 240 able adults, daily steps, 2 years, 50 seeds per point. Unit: one ration (Tier 1 for one person for one day).
- Types among able adults: free riders (swept), unconditional cooperators (15% as in the spec, or 3%), conditional cooperators (the rest). Every able adult draws HEXACO-H from a normal distribution (mean 3.1, sd 0.6).
- Each day a cooperator works with the probability given by the existing `civic_contribution_propensity` (trust = share of able adults who worked yesterday; 1 for unconditional cooperators), lowered by fatigue.
- Output = shifts × rations per shift × overtime, capped at need plus reserve refill and at installed capacity (1.2 rations per person). If shifts are short, those working lengthen their shift up to 2 times; long shifts raise fatigue (`update_agent_fatigue`).
- Reserve starts full at 180 days. Tier 1 is served through `lexicographic_allocate`.
- Ladder (master text Art. 5.2.2, 5.2.3): Mediation Panel of 3 after 14 consecutive missed days, Tier 3 exclusion after 28, floor-area reassignment after 56. Any resumed shift resets the count. Tier 1 and sortition eligibility are never touched (tested).

## Assumptions with no source

| Assumption | Value | Effect if wrong |
|---|---|---|
| Daily chance of resuming under measures 1, 2, 3 | 2%, 5%, 8% | Sets how much the ladder helps; divided by ten, the threshold drops from "none" to about 0.70 |
| Daily chance that a returned free rider stops again | 5% | Same direction |
| Days before each measure | 14 / 28 / 56 | The constitution says only "systematically refuses" |
| Overtime accepted by those working | up to 2 shifts, without limit in time | Without it the threshold falls into the observed band |
| Labour slack | 1.5 rations per person at full attendance | 1.25 to 2.0 moves the threshold from 0.50 to 0.70 |
| Coefficients of the propensity and fatigue formulas | as in `layer2_psychometrics.jl` | Weak response to peers; no decay of cooperation |
| Detection of missed shifts | perfect, free | Real audit costs and errors are absent |
| Panel time | 6 civic hours per case | Small |

## Open decisions for the maintainer

1. Which signal is called "collapse" in public text.
2. Whether the 15% unconditional cooperators of `simone-specs.md` §4 stays, given that the literature reports them as very rare.

## Not in the model

Arrivals and the entry period (draft Art. 9.1.4 / OL-23), skills, machine wear, seasons and shocks, strategic gaming of the ladder (one shift every 13 days), kinship and barter, audit error.
