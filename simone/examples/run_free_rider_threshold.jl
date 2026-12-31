#!/usr/bin/env julia
"""
    run_free_rider_threshold.jl

Challenge 1 (`simone-specs.md` §6.1), internal run: at what share of persistent free riders among the able
adults does Tier 1 fail, with and without the Art. 5.2.2 ladder?

SYNTHETIC AND UNCALIBRATED. Not externally reviewed. Model: `src/reciprocity_abm.jl`; assumptions and
definitions: `CHALLENGE1_MODEL_CARD.md`; sources for the reference band: `data/calibration_sources.md` §6.

Two collapse signals are recorded for every run:
  * floor breach: the reserve falls below the 30-day floor of Art. 6.1.2 (the cautious signal);
  * ration cut:   Tier 1 is served below 100%, equal needs assumed (Art. 1.3.5), i.e. the reserve is empty (the hard signal).
The critical share for a signal is the smallest share on the grid at which at least half of the seeds show it
within the horizon.

Usage:
    julia --project=simone simone/examples/run_free_rider_threshold.jl [seeds] [smoke]
Writes a markdown report to stdout. `smoke` runs a coarse grid with few seeds (used in CI).
"""

using Pkg
Pkg.activate(joinpath(@__DIR__, ".."); io = devnull)

using Simone
using Printf

const SMOKE = "smoke" in ARGS
const SEEDS = SMOKE ? 3 : (isempty(ARGS) ? 50 : parse(Int, ARGS[1]))
const GRID = SMOKE ? collect(0.0:0.2:1.0) : collect(0.0:0.025:1.0)
const BAND = (0.10, 0.35)   # free-rider shares observed in public-goods experiments (calibration_sources.md §6)

median_or_dash(v) = isempty(v) ? "-" : string(sort(v)[(length(v) + 1) ÷ 2])

"Runs every share on the grid for one scenario. Returns one summary row per share."
function sweep(; days = 730, ladder = LadderParams(), kwargs...)
    rows = NamedTuple[]
    for f in GRID
        floor_days = Int[]; cut_days = Int[]; part = 0.0; over = 0.0; cases = 0; excuses = 0
        for seed in 1:SEEDS
            r = run_reciprocity_model(ReciprocityParams(; free_rider_share = f, ladder = ladder, seed = seed, kwargs...); days = days)
            abs(r.conservation_residual) < 1e-6 || error("conservation violated at share $f, seed $seed")
            r.first_floor_breach_day > 0 && push!(floor_days, r.first_floor_breach_day)
            r.first_ration_cut_day > 0 && push!(cut_days, r.first_ration_cut_day)
            part += r.late_participation; over += r.late_overtime
            cases += r.panel_cases; excuses += r.burnout_excuses
        end
        push!(rows, (share = f, p_floor = length(floor_days) / SEEDS, p_cut = length(cut_days) / SEEDS,
                     floor_day = median_or_dash(floor_days), cut_day = median_or_dash(cut_days),
                     participation = part / SEEDS, overtime = over / SEEDS,
                     cases_per_year = cases / SEEDS / (days / 365), excuses = excuses))
    end
    return rows
end

"Smallest grid share with the signal in at least half of the seeds; `nothing` if none on the grid."
function critical_share(rows, field)
    i = findfirst(r -> getfield(r, field) >= 0.5, rows)
    return i === nothing ? nothing : rows[i].share
end

"Last share with no seed failing and first share with every seed failing (the transition width)."
function transition(rows, field)
    lo = findlast(r -> getfield(r, field) == 0.0, rows)
    hi = findfirst(r -> getfield(r, field) == 1.0, rows)
    return (lo === nothing ? "-" : @sprintf("%.3f", rows[lo].share), hi === nothing ? "-" : @sprintf("%.3f", rows[hi].share))
end

fmt_share(x) = x === nothing ? "> $(GRID[end]) (not reached)" : @sprintf("%.3f", x)
function band_note(x)
    x === nothing && return "above the band"
    x > BAND[2] ? "above the band" : x >= BAND[1] ? "INSIDE the band" : "below the band"
end

function print_detail(title, rows)
    println("\n### ", title, "\n")
    println("| Share of free riders | Floor breach (share of seeds) | Median day | Ration cut (share of seeds) | Median day | Participation, last 90 days | Shift length of those working (1 = normal) | Panel cases per year |")
    println("|---|---|---|---|---|---|---|---|")
    for r in rows
        @printf("| %.3f | %.2f | %s | %.2f | %s | %.3f | %.2f | %.0f |\n", r.share, r.p_floor, r.floor_day, r.p_cut,
                r.cut_day, r.participation, r.overtime, r.cases_per_year)
    end
end

function main()
    off = LadderParams(enabled = false)
    weak = (0.01, 0.025, 0.04)
    faint = (0.002, 0.005, 0.008)
    scenarios = [
        ("Base (spec: 15% unconditional, slack 1.5, overtime up to 2x, 2 years)", (;)),
        ("Unconditional cooperators 3% instead of 15%", (; unconditional_share = 0.03)),
        ("No overtime accepted", (; max_overtime_factor = 1.0)),
        ("Labour slack 1.25", (; labour_slack = 1.25)),
        ("Labour slack 2.0", (; labour_slack = 2.0)),
        ("Weak response to the ladder (return chances halved)", (; return_hazard = weak)),
        ("Faint response to the ladder (return chances divided by ten)", (; return_hazard = faint)),
        ("Horizon 5 years", (; days = 1825)),
        ("Pessimistic: 3% unconditional, no overtime, weak response", (; unconditional_share = 0.03, max_overtime_factor = 1.0, return_hazard = weak)),
    ]

    println("# Challenge 1: free-rider threshold, internal run\n")
    println("**SYNTHETIC AND UNCALIBRATED. Not externally reviewed.** Generated by `examples/run_free_rider_threshold.jl` ",
            "($(SEEDS) seeds per point, shares $(GRID[1]) to $(GRID[end]) in steps of $(GRID[2] - GRID[1]), 300 people, 240 able adults). ",
            "Everything below this line up to the section \"Reading\" is script output.\n")
    println("Reference band for the share of free riders in public-goods experiments: $(BAND[1]) to $(BAND[2]) (`data/calibration_sources.md` §6).\n")
    println("## Critical share by scenario\n")
    println("| Scenario | Ladder | Critical share, floor breach | vs band | Transition (no seed fails / all seeds fail) | Critical share, ration cut | vs band |")
    println("|---|---|---|---|---|---|---|")
    detail = Dict{String, Any}()
    for (name, kw) in scenarios
        for (label, lad) in (("off", off), ("on", LadderParams()))
            rows = sweep(; ladder = lad, kw...)
            cf = critical_share(rows, :p_floor); cc = critical_share(rows, :p_cut)
            lo, hi = transition(rows, :p_floor)
            @printf("| %s | %s | %s | %s | %s / %s | %s | %s |\n", name, label, fmt_share(cf), band_note(cf), lo, hi,
                    fmt_share(cc), band_note(cc))
            name == scenarios[1][1] && (detail[label] = rows)
            if any(r -> r.excuses > 0, rows)
                println("<!-- burnout excuses occurred in: $name, ladder $label -->")
            end
        end
    end
    print_detail("Base scenario, ladder off", detail["off"])
    print_detail("Base scenario, ladder on", detail["on"])
    total_excuses = sum(r.excuses for r in detail["on"])
    println("\nBurnout excuses granted by the Mediation Panel in the base scenario with the ladder on: $(total_excuses).")
end

main()
