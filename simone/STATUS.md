# SIMONE status inventory

**Date:** 2026-12-10, section 6 rewritten 2026-12-31. **Scope:** what exists in `simone/` against `simone-specs.md`.
**Legend:** DONE = implemented and exercised by a test or a working script; PARTIAL = some functions exist but are not coupled, or are simpler than the spec; MISSING = nothing in the tree.

## 1. Summary

The package has a working core: an aggregate ODE village (Model A), an Agents.jl village of 300 identical agents (Model B), and a docking test showing they agree (0.3% max relative error over 30 days). Around it sit standalone functions for each of the four layers. The layers are **not coupled**: no run feeds Layer 0 into Layer 1, Layer 1 into the agents, or agent behaviour into Layer 3. The agents in Model B have no behaviour (compliance is fixed at 1.0, no psychometrics, no labour, no sanctions). None of the three falsification challenges has been run in the sense of the spec.

## 2. Layers

| Layer | Status | What exists | What is missing |
|---|---|---|---|
| 0 Biophysical | PARTIAL | `src/layer0_abiotic.jl`: one-box aquifer step (recharge, baseflow, extraction), soil nitrogen step, box-shaped drought multiplier. Tested in `test/test_layers.jl`. | Darcy flow between layers, Penman-Monteith, river flow, P and K, SOM, hourly solar/wind, exergy (`ΔH − T₀ΔS`), ECC vector, any ingestion of ERA5 / HydroSHEDS / SoilGrids. Archetype JSONs in `data/archetypes/` are illustrative. |
| 1 Technosphere | PARTIAL | `src/layer1_leontief.jl`: Hawkins-Simon check, Leontief inverse, gross output, Art. 3.1.6 autarkic closure audit, Weibull hazard and survival functions. Data: 4-, 12- and 14-sector matrices (all illustrative). `src/aggregate_ode.jl`: bounded stock-flow ODE. Tested in `test_conservation.jl`, `test_autarkic_closure.jl`, `test_bounds.jl`, `test_kink_step.jl`. | Flow graphs (hydro, grid, transit), BOM and spare-parts inventories, Weibull wear applied to any asset over time (the functions are never called by a run), analog interlocks, the quadratic convex allocator of Art. 3.1.5. |
| 2 Agents | PARTIAL (thin) | `src/agent_abm.jl`: `Villager` agent with needs and a fixed `compliance_rate`; 300 identical agents. `src/layer2_psychometrics.jl`: `PsychometricProfile` (HEXACO-H, Camerer k, fatigue), a contribution propensity formula and a fatigue update. `src/docking.jl`: ODE vs ABM docking. | The psychometric profile is **not attached to the agents** and never drives a decision. No labour, shifts or skills; no work/shirk choice (the spec's utility function); no Fehr-Gächter typology; no social graph, kinship bias, shadow barter or assembly capture. |
| 3 Institutions | PARTIAL | `src/layer3_sortition.jl`: odd-parity check, 75% vote evaluation, jury draw, Art. 5.2.3 eligible pool (cooldown only), Art. 4.3.5 petition intake with a public-seed RNG. Tested in `test_layers.jl`, `test_petition_intake.jl`. Since 2026-12-19: `src/layer3_reciprocity_ladder.jl`, the Art. 5.2.2 ladder with assumed delays, tested in `test_reciprocity.jl`. | Drawn mandate lengths and seat-by-seat renewal, hiatus over time, restorative justice and civil custody, deliberation (the first two exist only in the Python benchmarks). |

## 3. L_min allocation engine

**PARTIAL, the most complete part.** `lexicographic_allocate` exists in two forms in `src/layer1_leontief.jl`: a scalar version (one stock, three tiers) and a matrix version that charges each tier its gross requirement `(I − A)⁻¹ d` and serves tiers in strict order, scaling a tier uniformly when it cannot be met in full (the same fraction of need for everyone, Art. 1.3.5). Both are tested. Missing: the quadratic objective with the weight matrix `W` of Art. 3.1.5, the labour term `L_labor` in the constraint, multi-vector deficits beyond the Leontief capacities, and any daily loop that calls it inside a running simulation.

## 4. Falsification challenges

| Challenge | Status | Evidence in the tree |
|---|---|---|
| 1 Free-rider threshold `C_crit` | **PARTIAL since 2026-12-19: first internal run** | `src/reciprocity_abm.jl`, `src/layer3_reciprocity_ladder.jl`, `examples/run_free_rider_threshold.jl`, results in `benchmarks/results/challenge1_free_rider_threshold_results.md`, assumptions in `CHALLENGE1_MODEL_CARD.md`. Synthetic, uncalibrated, not externally reviewed, closed village without arrivals. Before this run nothing measured it: `examples/run_hexaco_tipping_point.jl` (named as the base in `TODO.md` Task 8.0) does not use the package's ABM: it adds Gaussian noise to energy demand in a plain loop and measures distance from the ODE, not Tier 1 failure; its result is uninformative (see 5.2). `benchmarks/sim_qa_30_seed_node_capacity.py` is a related synthetic stdlib model (labour vs installed capacity, admission rules) and states that challenge 1 is NOT_RUN. |
| 2 Demarchic capture | PARTIAL (static only) | `examples/run_sybil_sortition_attack.jl` computes the binomial chance that a faction holds 60% or 75% of one random draw. `benchmarks/sim_qa_18_summons_refusal.py` has a synthetic faction-capture section. Not modelled: k ≥ 3 strategic agents, the 60% threshold while seats renew one by one, information asymmetry. `oasis/sim_resolutions_qa.md` lists SIM-QA-19 RED-2 as NOT_RUN for this reason. |
| 3 Inter-basin reciprocity | **MISSING** | No multi-node model, no trade, no terms-of-trade dynamics. `benchmarks/sim_qa_10_embargo.jl` is a single-economy embargo test, not challenge 3. |

## 5. What runs (2026-12-10, macOS, Julia 1.13.2, Python 3)

### 5.1 Test suite
`julia --project=simone -e 'using Pkg; Pkg.test()'`: **219 of 219 pass** on 2026-12-19 and 2026-12-31 (178 on 2026-12-10, before `test_reciprocity.jl`). CI (`.github/workflows/simone_ci.yml`) runs the same suite on Julia 1.10 plus one example.

### 5.2 Julia examples and benchmarks

| Script | Result |
|---|---|
| `examples/run_single_village_docking.jl` | runs; max relative error 0.003, PASS |
| `examples/run_autarkic_closure_audit.jl` | runs |
| `examples/run_orthogonal_seed_nodes_audit.jl` | runs (also in CI) |
| `examples/run_variable_solar_ensemble.jl` | runs |
| `benchmarks/sim_qa_10_embargo.jl` | runs |
| `examples/run_full_4layer_year.jl` | runs since 2026-12-19 (was reading a field `percentage` that the vote function no longer returns). The "4-layer" coupling is nominal: the assembly vote is hard-coded at 81 of 101 and the L_min result is not used. |
| `examples/run_hexaco_tipping_point.jl` | runs since 2026-12-19 (was `"-" * 72`). Its output shows 0.00% divergence at every sigma because the battery is full at the end in every case, yet it prints that sigma >= 0.25 breaks the mean field: the printed interpretation is not supported by its own numbers. |
| `examples/run_sybil_sortition_attack.jl` | runs since 2026-12-19 (same `"-" * 88` bug). |
| `examples/run_lmin_drought_stress_test.jl` | runs since 2026-12-19 (was reading JSON keys `node_name` and `rain_daily_liters`; the files use `name` and `rain_daily_l`). It prints "[PASS] Hawkins-Simon ... verified" without computing it. |

`benchmarks/benchmark_solvers.jl` was not run (timing only).

### 5.3 Python benchmarks
All 12 scripts exited 0 on 2026-12-10 (`sim_qa_18_current_text`, added 2026-12-31, also runs): `sim_qa_11`, `12`, `13`, `14`, `18_h7_part_time`, `18_summons_refusal` (slow, several minutes), `19_h5_h6_second_reading`, `19_tier_representativeness`, `21_small_node`, `21_x8_set_b_fill`, `29_reidentification`, `30_seed_node_capacity`. `data/validate_datasets.py` exits 0. Outputs were not compared line by line with the stored files in `benchmarks/results/`.

## 6. The spec against the master text

Every article cited by `simone-specs.md` was compared with the master text on 2026-12-31 and the spec was corrected (version 1.1.0). The differences were:

| Topic | Spec 1.0.0 | Master text |
|---|---|---|
| Refusal of shifts (5.2) | 4 automated stages; stage 3 revokes the franchise, stage 4 clamps the dwelling to Tier 1 and reroutes utilities | 3 measures: panel of 3, exclusion from Tier 3, floor area above the Tier 1 baseline where it causes unreciprocated loads. Tier 1 and political rights never touched |
| Mandates (4.2) | fixed: 3, 6, 12, 18 and 24 months | panels hold no mandate; other bodies have lengths drawn by lot, never over 18 months |
| Renewal (4.3.3) | 25% of seats every 91 days, 30-day mentorship | neither exists; seats renew one by one, hiatus twice the length served |
| Council threshold (4.2.1, 4.2.2) | not mentioned | council only from 100-200 adults, assembly of residents below |
| Votes (4.5) | 75% also for "fundamental right revocations" | rights can be expanded, never diminished; 60% is the default; 75% is a closed list |
| Shortage (1.3.5) | identical cut for everyone, cited to 3.6.2 | transfers, then a bounded draw, then a certified shortage shared in proportion to need |
| Custody (8.4-8.6) | direct tribunal, "Custodia Civilis Territorialis" | three-stage ladder; civil custody; 72-hour validation; review every 180 days at 60% |
| Reserves (3.5.2) | 12-24 months of grain, 36 of hardware | 12-24 months of Tier 1 output |
| Inter-basin (10.3) | compacts only | also a forum drawn by lot, and Tier 1 solidarity without return |
| Citations | 3.1.5 for the quadratic solver, 6.1.3 and 7.1.4 for interlocks, 5.1.3 for matching intervals, 1.4.3 for the license | 3.1.5 asks for input-output matrices; fallbacks are 6.5.2-6.5.4; 5.1.3 sets effort multipliers; open works are 1.5.2 |

Code and results that used an old rule:

- `examples/run_full_4layer_year.jl`: a council of 15 released reserves at 75%. Now the Bioregional Assembly of 101 by simple majority (Art. 3.6). Run again; no stored result.
- `examples/run_sybil_sortition_attack.jl`: only the 75% threshold, and a claim of immunity. Now also 60%, the default; at 60% a 33% faction holds 9 of 15 seats in 2.9% of draws. Run again; no stored result.
- `examples/run_orthogonal_seed_nodes_audit.jl`: the scripted vote is now an emergency decree at 60%. Run again.
- `ODD_PROTOCOL.md`: 75% for every vote; corrected.
- `sim_qa_18_summons_refusal` and Part 3 of `sim_qa_18_h7_part_time`: old mandates. Run again as `sim_qa_18_current_text`; the old results are kept and marked superseded.
- `sim_qa_21_small_node`, `sim_qa_19_h5_h6_second_reading`, `sim_qa_11_petition_dos`: outdated baselines or labels, marked in the result files. They were not run again, because the adopted rules are already covered there or in `sim_qa_21_x8_set_b_fill`.
- The challenge 1 model already followed Art. 5.2.2. Its equal rations assume equal needs, which is now stated.

## 7. Other notes

- `Manifest.toml` is git-ignored; `Manifest-v1.10.toml` is the pinned file for CI. Local runs on newer Julia resolve their own versions, so local and CI results can differ in the last digits.
- All matrices and archetypes are marked illustrative; no SIMONE number is calibrated yet (`data/calibration_sources.md`).
- Phase 7 (four layers) consists of baselines that are not connected to each other. `README.md` and `TODO.md` said "done" until 2026-12-31 and now say this.
