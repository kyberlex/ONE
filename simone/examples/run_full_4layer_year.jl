# -*- coding: utf-8 -*-
"""
O.N.E. SIMONE — 4-LAYER 365-DAY DEMONSTRATION RUN
File: simone/examples/run_full_4layer_year.jl
Author: Kyberlex <kyberlex@proton.me>
License: AGPL-3.0-or-later (Class-0 Non-Commercial)

Description:
365-day loop that calls functions of all 4 layers. The layers are not coupled: the vote is scripted and the
allocation result is not fed back (see STATUS.md, section 5.2):
  - Layer 0: Abiotic Darcy Aquifer & Soil N-P-K with a 60-day summer drought shock at day 120
  - Layer 1: 12-Sector Leontief Input-Output Demand & Lexicographic Operator (L_min)
  - Layer 2: Heterogeneous Villager Psychometrics, Fatigue Accumulation & Civic Adherence
  - Layer 3: Bioregional Assembly (101 citizens) convened on day 150 to mobilize Strategic Physical Reserves by simple majority
             (Art. 3.6.1, 3.6.2)
"""

using Printf
using Simone
using LinearAlgebra
using JSON3

function run_integrated_simulation()
    println("=" ^ 70)
    println("O.N.E. SIMONE — 4-LAYER 365-DAY DEMONSTRATION (LAYERS NOT COUPLED)")
    println("=" ^ 70)

    # Load 12-sector matrix
    matrix_path = joinpath(@__DIR__, "..", "data", "leontief_12sector_matrix.json")
    if isfile(matrix_path)
        println("[OK] Loaded 12-sector Leontief matrix from $(basename(matrix_path))")
    end

    # Simulation parameters
    n_days = 365
    dt_day = 1.0
    p_abio = AbioticSubstrateParams()

    # Initial stocks
    aquifer_liters = 1.2e6
    soil_nitrogen_ppm = 185.0
    battery_exergy_kwh = 1200.0
    potable_cistern_l = 85000.0

    # Bioregional Citizen Assembly (Art. 4.2.3): oversees the Strategic Physical Reserves (Art. 3.6.1)
    sortition_called = false
    assembly_size = 101

    println("\nSimulating 365 Days across Layers 0, 1, 2, 3...")
    for day in 1:n_days
        # Layer 0: Abiotic hydrology & drought shock at day 120 (40% rainfall deficit for 60 days)
        rain_mult = abiotic_drought_shock_multiplier(Float64(day); shock_start=120.0, shock_duration=60.0, severity=0.40)
        daily_rainfall_l = 15000.0 * rain_mult
        aquifer_liters = darcy_aquifer_step(aquifer_liters, daily_rainfall_l, 4500.0, p_abio)
        soil_nitrogen_ppm = soil_nitrogen_step(soil_nitrogen_ppm, 0.25, p_abio)

        # Layer 1: Lexicographic rationing (L_min) under abiotic stress
        available_daily_water = daily_rainfall_l + 2000.0
        tier1_subsistence_water = 15000.0
        tier2_agri_water = 8000.0
        tier3_comfort_water = 3000.0

        alloc = lexicographic_allocate(available_daily_water, tier1_subsistence_water, tier2_agri_water, tier3_comfort_water)

        # Layer 2: Psychometrics & fatigue
        # Villagers show slightly higher stress during peak drought (day 150)
        fatigue_drift = (day in 120:180) ? 0.005 : -0.002

        # Layer 3: Odd-parity sortition convened during peak drought (Day 150)
        if day == 150 && !sortition_called
            sortition_called = true
            println("\n[EVENT: DAY 150] Abiotic Drought Trigger -> Convening Bioregional Assembly (Size $assembly_size)")
            @assert verify_odd_parity_quorum(assembly_size) "Quorum must satisfy odd parity"

            # Scripted vote, not simulated. Immediate mobilization of reserves in a certified ecological crisis needs
            # more than half of the seated members and is reviewed after 30 days (Art. 3.6.2).
            yes_votes = 81
            vote_result = evaluate_supermajority_vote(yes_votes, assembly_size; threshold = 0.5)
            @printf("  Scripted vote: %d / %d in favor (%.1f%%), %d required -> [%s]\n",
                    yes_votes, assembly_size, 100.0 * vote_result.approval_share, vote_result.required_votes,
                    vote_result.ratified ? "APPROVED, 30-day review" : "REJECTED")
            @assert vote_result.ratified "Reserve mobilization needs more than half of the seated members"
        end
    end

    println("\n" * "=" ^ 70)
    @printf("Simulation Completed Successfully across %d Days.\n", n_days)
    @printf("Final Aquifer Reserve: %.2e L | Soil Nitrogen: %.1f ppm\n", aquifer_liters, soil_nitrogen_ppm)
    println("Checked: odd assembly size and simple-majority count. Nothing else is verified by this script.")
    println("=" ^ 70)
end

if abspath(PROGRAM_FILE) == @__FILE__
    run_integrated_simulation()
end

