#!/usr/bin/env julia
"""
    run_sybil_sortition_attack.jl

Probability that a faction holds enough seats of one random draw to carry a vote alone (Constitution Art. 4.2, 4.5).

Two thresholds are computed: 60%, the default for every ordinary decision, and 75%, needed only for the matters of
Art. 4.5.1. The calculation is an exact binomial tail for a single draw from a large population. It leaves out refusal
of the summons, renewal over time, persuasion of other members, and false identities in the register.

Usage:
    julia --project=simone simone/examples/run_sybil_sortition_attack.jl
"""

using Pkg
Pkg.activate(joinpath(@__DIR__, ".."))

using Simone
using Printf

# Compute binomial coefficient (n choose k) with high numerical stability
function log_binomial(n::Int, k::Int)
    if k < 0 || k > n
        return -Inf
    end
    k = min(k, n - k)
    val = 0.0
    for i in 1:k
        val += log(n - i + 1) - log(i)
    end
    return val
end

# Exact probability P(X >= ceil(threshold * n)) for X ~ Binomial(n, p)
function prob_capture(n::Int, p::Float64, threshold::Float64)
    prob_total = 0.0
    for k in ceil(Int, threshold * n):n
        prob_total += exp(log_binomial(n, k) + k * log(p) + (n - k) * log(1.0 - p))
    end
    return min(1.0, prob_total)
end

fmt_prob(p) = p < 1e-15 ? "< 1.0e-15" : @sprintf("%.2e", p)

function run_sortition_attack_audit()
    bodies = [
        (3, "Local Mediation Panel"),
        (15, "Neighborhood Sortition Council"),
        (101, "Bioregional Citizen Assembly"),
        (301, "Continental Governance Chamber"),
        (1001, "Global Commons Assembly")
    ]
    fractions = [0.15, 0.25, 0.33, 0.45]

    println("=" ^ 92)
    println(" SIMONE.JL: CHANCE THAT A FACTION CARRIES A VOTE ALONE (exact binomial, one draw, synthetic)")
    println("=" ^ 92)
    for (threshold, use) in ((0.60, "default threshold, ordinary decisions"), (0.75, "matters of Art. 4.5.1 only"))
        @printf("\nThreshold %.0f%% (%s)\n", 100 * threshold, use)
        @printf("%-6s | %-32s | %-11s | %-11s | %-11s | %-11s\n",
                "Seats", "Body", "Faction 15%", "Faction 25%", "Faction 33%", "Faction 45%")
        println("-" ^ 92)
        for (n, label) in bodies
            cells = [fmt_prob(prob_capture(n, f, threshold)) for f in fractions]
            @printf("%-6d | %-32s | %-11s | %-11s | %-11s | %-11s\n", n, label, cells...)
        end
    end
    println("\nReading:")
    @printf("  - A council of 15 decides at 60%%: a 33%% faction holds 9 seats in %.1f%% of draws, a 45%% faction in %.1f%%.\n",
            100 * prob_capture(15, 0.33, 0.60), 100 * prob_capture(15, 0.45, 0.60))
    println("    Councils do decide on local commons; the second reading of Art. 4.3.6 exists for this risk.")
    println("  - From 101 seats the chance is small for factions up to a third, and not negligible for larger ones at 60%.")
    println("  - One draw only: refusal by others raises a faction's share (see SIM-QA-18). This is not proof of immunity.")
    println("=" ^ 92)
end

if abspath(PROGRAM_FILE) == @__FILE__
    run_sortition_attack_audit()
end

