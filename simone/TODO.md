# **SIMONE Implementation Roadmap & Engineering Taskboard (`TODO.md`)**

**Document Version:** `0.2.0-HIGH-FIDELITY`  
**Target Package:** `Simone.jl` (Scientific Co-Simulation Engine)  
**Lead Technical Co-Steward (Pillar 3):** 🔍 **OPEN POSITION (Priority Search: Lead Julia Systems Modeler)** — See [GitHub Discussion #11](https://github.com/kyberlex/ONE/discussions/11)  
**Phase 1 Contributor (Docking Proposal):** Rainer Rodrigues ([`@rainerrodrigues`](https://github.com/rainerrodrigues))  
**Architectural Authority:** Kyberlex ([`kyberlex@proton.me`](mailto:kyberlex@proton.me))  
**Governing Invariants:** Class-0 Non-Commercial (AGPL-3.0-or-later), Thermodynamic Mass/Energy Conservation, Pure Julia Implementation.

---

## **I. OVERVIEW & STRATEGIC RATIONALE (THE PATH TO THE FOUNDATION)**

The full formal specification for SIMONE is defined in [`simone/simone-specs.md`](simone-specs.md).

### **The Foundation Mandate (Class-0 Constraint):**
Foundation ONE will **only** be legally chartered under Swiss Civil Law (ZGB Art. 80 ff.) **AFTER** the Living Constitution is simulated in `Simone.jl` at the highest possible level of fidelity across all 4 bio-socio-technical layers, and the results are subjected to a second adversarial stress-test by external domain critics.

### **The Multi-Phase Roadmap:**
1. **Phases 1–3 (Single-Village Docking Baseline):** Follows the **Axtell Docking Discipline (1996)** originally proposed by Rainer Rodrigues ([Discussion #11](https://github.com/kyberlex/ONE/discussions/11)) to verify that aggregate continuous ODEs match discrete micro-agent ABM trajectories in the homogeneous limit.
2. **Phases 4–6 (Thermodynamic & Peer Substrate Integration):** Leontief physical conservation audits, ODD documentation, and REA event stream ingestion.
3. **Phases 7–8 (High-Fidelity 4-Layer Architecture & Genesis Lock):** Multi-layer scaling integrating **Pillar 1 (Biophysical Economics)** and **Pillar 2 (Governance & Sortition)** for final constitutional hardening prior to the Genesis Lock.

```
┌─────────────────────────────────────────────────────────┐
│               THE AXTELL DOCKING DISCIPLINE             │
│                                                         │
│  [Model A: Aggregate ODE Stock-Flow]                    │
│    Stocks: Energy (kWh), Water (L), Calories (kcal)     │
│                         │                               │
│                         ▼                               │
│               Docking Benchmark (1996)                  │
│       Does ABM match ODE in homogeneous limit?          │
│                         ▲                               │
│                         │                               │
│  [Model B: Agents.jl + DiffEq Micro-Agents]             │
│    Homogeneous agents -> Heterogeneous agents           │
└─────────────────────────────────────────────────────────┘
```

---

## **II. PHASE 0: PACKAGE SCAFFOLDING & ENVIRONMENT INITIALIZATION**

- [x] **Task 0.1: Standard Julia Package Layout (Docking-First Architecture)**
  - Initialize `Project.toml` with uuid `b2b61d84-dce6-43b0-95cf-c312a3dc4fc9`, authors Kyberlex & Rainer Rodrigues, AGPL-3.0-or-later license, and Julia `>= 1.10` compatibility.
  - Setup streamlined directory hierarchy without premature empty layers:
    ```
    simone/
    ├── Project.toml              # Package definition, registered Julia dependencies
    ├── README.md                 # Scientific overview, docking discipline, quickstart
    ├── simone-specs.md           # Formal multi-layer systems engineering specification
    ├── TODO.md                   # Engineering taskboard & Single-Village roadmap
    ├── src/
    │   ├── Simone.jl             # Main module entrypoint & API exports
    │   ├── aggregate_ode.jl      # Model A: Continuous stock-flow ODE system
    │   ├── agent_abm.jl          # Model B: Discrete-agent model via Agents.jl
    │   └── docking.jl            # Axtell docking benchmark and error metrics
    └── test/
        ├── runtests.jl           # Top-level test runner
        ├── test_conservation.jl  # Leontief physical mass & energy balance invariants
        └── test_docking.jl       # Statistical equivalence tests (Model A vs Model B)
    ```
- [x] **Task 0.2: Core Dependency Definition**
  - Differential equation solvers: `DifferentialEquations.jl`, `ModelingToolkit.jl`
  - Agent-based framework: `Agents.jl` (v6+)
  - Linear algebra & optimization: `LinearAlgebra.jl`
  - Data structures & IO: `DataFrames.jl`, `StaticArrays.jl`, `JSON3.jl`
  - Testing suite: `Test.jl`, `BenchmarkTools.jl`

---

## **III. PHASE 1: SINGLE-VILLAGE AGGREGATE ODE MODEL (MODEL A)**

- [x] **Task 1.1: State Vector & Differential Equations Formulation** *(Baseline in `src/aggregate_ode.jl`)*
  - Define state vector $\mathbf{S}(t) = [E(t), W(t), C(t), P(t)]^T$ in strict physical units.
- [x] **Task 1.2: Stock and Flow Dynamics** *(Baseline in `src/aggregate_ode.jl`)*
  - Inflows (solar, rain, crops) vs outflows (metabolism, transmission, decay).
- [x] **Task 1.3: Solver Configuration & Numerical Stability** *(Benchmark in `benchmarks/benchmark_solvers.jl`)*
  - Evaluated `Tsit5()`, `Rodas5P()`, and `Rosenbrock23()` under stiff cloud/grid drops.

---

## **IV. PHASE 2: AGENTS.JL MICRO-MODEL (MODEL B)**

- [x] **Task 2.1: Human Agent Struct Definition** *(Baseline in `src/agent_abm.jl`)*
  - `@agent struct Villager(NoSpaceAgent)` with biological, productive, and psychological states.
- [x] **Task 2.2: Continuous-Time Environment Coupling** *(Baseline in `src/docking.jl`)*
  - Couple discrete-time agent stepping with continuous environmental stock updates.

---

## **V. PHASE 3: AXTEL DOCKING TEST & CORRECTNESS INVARIANTS**

- [x] **Task 3.1: Homogeneous Limit Configuration** *(Verified in `test/test_docking.jl`)*
  - $N = 300$ homogeneous agents under identical inflows.
- [x] **Task 3.2: Automated Statistical Equivalence Test** *(Verified in `test/test_docking.jl`)*
  - $||\mathbf{S}_{\text{ODE}}(t) - \mathbf{S}_{\text{ABM}}(t)|| \le 10^{-3}$ verified.
- [x] **Task 3.3: Heterogeneity Stress Activation** *(Implemented in `examples/run_hexaco_tipping_point.jl`)*
  - Sweeps behavioral variance $\sigma_H$ to identify critical tipping threshold.

---

## **VI. PHASE 4: THERMODYNAMIC CONSERVATION INVARIANTS & UNIT AUDIT**

- [x] **Task 4.1: Physical Leontief Conservation Tests** *(Verified in `test/test_conservation.jl`)*
  - First and second law conservation checks ($\sum \text{Inflows} - \sum \text{Outflows} = \frac{d\mathbf{S}}{dt}$).
- [x] **Task 4.2: Audit of Web Sandbox Formulas** *(Documented in `data/calibration_sources.md`)*
  - Cross-referenced toy web formulas against physical thermodynamics.

---

## **VII. PHASE 5: EXTERNAL SCIENTIFIC REVIEW & ADVISORY PIPELINE**

- [ ] **Task 5.1: Review of `Sirens.jl` Co-Simulation Framework** *(Awaiting external community assessment)*
- [x] **Task 5.2: Formal ODD Protocol Documentation** *(Published in `ODD_PROTOCOL.md`)*
  - Full Overview, Design concepts, and Details protocol paper for peer review.

---

## **VIII. PHASE 6: P2P SUBSTRATE COUPLING & REA EVENT DOCKING**

- [x] **Task 6.1: Ingestion Adapter for Elohim `epr-rea` Biophysical Events** *(Implemented in `src/rea_adapter.jl`)*
  - JSON deserializer for FlowEvents (`data/sample_rea_events.json`) mapped into state vectors.

---

## **IX. PHASE 7: HIGH-FIDELITY 4-LAYER INTEGRATION (`simone-specs.md`)**

Open. Each layer has a baseline: standalone functions with tests. No layer feeds another in any run ([`STATUS.md`](STATUS.md), sections 2 and 7).

- [ ] **Task 7.1: Layer 0 — Abiotic & Hydrological Substrate** *(Baseline only, in `src/layer0_abiotic.jl`)*
- [ ] **Task 7.2: Layer 1 — Technical-Productive Logistics & Leontief Invariants** *(Baseline only, in `src/layer1_leontief.jl` & `data/leontief_12sector_matrix.json`)*
- [ ] **Task 7.3: Layer 2 — Heterogeneous Agent Psychometrics** *(Baseline only, in `src/layer2_psychometrics.jl`)*
- [ ] **Task 7.4: Layer 3 — Institutional State Machines & Demarchy** *(Baseline only, in `src/layer3_sortition.jl` & `src/layer3_reciprocity_ladder.jl`)*
- [ ] **Task 7.5: Connect the four layers in one run** *(nothing yet; `examples/run_full_4layer_year.jl` calls the functions side by side)*
- [ ] **Task 7.6: Data for the true desert (`NODE-06`) and the two extreme tests** *(sub-arctic, atoll; `simone-specs.md`, "Test Places")*
  - Archetype files in `data/archetypes/` with a source for each value, or "assumed". `arid_solar_basin.json` is semi-arid (320 mm of rain a year), not a desert.
- [ ] **Task 7.7: Reproduce one real community whose data are known** *(a goal, not a condition for testing O.N.E.)*

---

## **X. PHASE 8: DUAL-PILLAR INTEGRATION & SWISS FOUNDATION GENESIS LOCK**

- [ ] **Task 8.0: Challenge 1, Free-Rider Threshold ($C_{\text{crit}}$), internal run** *(requested 2026-11-16 by `SIM-QA-30` decision D-30.3; first internal, then queued for external review under Task 8.1)*
  - Goal: the share of persistent non-contributors at which Tier 1 fails before the Art. 5.2 sanction ladder restores reciprocity (`simone-specs.md`, challenge 1).
  - Build on the existing Model B (`src/agent_abm.jl`, `src/layer2_psychometrics.jl`) and the sweep of `examples/run_hexaco_tipping_point.jl`; do not start a new model.
  - Add: (1) a sweep of the persistent non-contributor share; (2) the Art. 5.2.2 ladder (mediation panel, exclusion from Tier 3, *ipso jure* return at the first shift, Tier 1 never touched); (3) arrivals from outside with the entry period and core hospitality of draft Art. 9.1.4 / OL-23 (`oasis/sim_resolutions_qa.md`, `SIM-QA-30`), including the case where installed capacity, not labour, binds.
  - Compare with the synthetic stdlib model [`benchmarks/sim_qa_30_seed_node_capacity.py`](benchmarks/sim_qa_30_seed_node_capacity.py): does capacity still bind before labour in a seed node once agents, fatigue and sanctions are modelled?
  - Output: an example script and a results file in `benchmarks/results/`, labelled synthetic and not externally reviewed; then update `SIM-QA-30` (OL-23 values, residuals).
  - Shortest path to a first reproducible result (from the inventory in [`STATUS.md`](STATUS.md), 2026-12-10). Arrivals (point 3 above) come after step 8.
    1. [x] Model card: [`CHALLENGE1_MODEL_CARD.md`](CHALLENGE1_MODEL_CARD.md). Free-rider share set directly and swept; both collapse signals recorded. Sources for the reference band in `data/calibration_sources.md` §6. Two maintainer decisions still open (listed in the card).
    2. [x] Agent state: `Citizen` in `src/reciprocity_abm.jl` (new constructor; docking untouched).
    3. [x] Labour to Tier 1 output, reserve, pro-rata service through `lexicographic_allocate`.
    4. [x] Daily decision from `civic_contribution_propensity`, fatigue from `update_agent_fatigue`.
    5. [x] Art. 5.2.2 ladder: `src/layer3_reciprocity_ladder.jl`.
    6. [x] Tests: `test/test_reciprocity.jl` (ladder invariants, conservation, determinism, two closed-form limits in place of an ODE docking, since the model is in rations and has no ODE twin yet).
    7. [x] Sweep: `examples/run_free_rider_threshold.jl` (grid of shares 0 to 1 instead of bisection, 50 seeds, nine scenarios).
    8. [x] Results: [`benchmarks/results/challenge1_free_rider_threshold_results.md`](benchmarks/results/challenge1_free_rider_threshold_results.md); smoke run added to CI. Comparison with `sim_qa_30` is not possible yet (no arrivals in this model).
  - Next, in order of effect on the result:
    9. [ ] Arrivals with the entry period and core hospitality of draft Art. 9.1.4 / OL-23; then the comparison with `sim_qa_30` and the update of `SIM-QA-30`.
    10. [ ] A sourced rule for how conditional cooperators respond to peers (the current formula does not reproduce the decay of cooperation seen in experiments) and a limit on how long overtime is accepted.
    11. [ ] Evidence or bounds for the response to each ladder measure; strategic gaming of the count (one shift every 13 days); audit cost and error.
- [ ] **Task 8.1: Pillar 1 (Biophysical Economics) Stress-Test**
  - Co-Steward of Economy runs abiotic deficit shocks through `Simone.jl` with external heterodox/ecological economists. Includes external review of Task 8.0.
- [ ] **Task 8.2: Pillar 2 (Governance & Law) Stress-Test**
  - Co-Steward of Governance verifies demarchic immunity against factional capture and oligarchic drift.
- [ ] **Task 8.3: Swiss Foundation Genesis Lock (ZGB Art. 80 ff.)**
  - Deposit hardened constitutional diff as Statutory Annex I upon formal notarial incorporation.

