"""
    reciprocity_abm.jl

Challenge 1 model (`simone-specs.md` §6.1): a village whose Tier 1 output depends on shifts worked, with
heterogeneous citizens (Layer 2) and the Art. 5.2.2 ladder (Layer 3). Built with Agents.jl next to Model B;
`initialize_village_abm` and the docking tests are not touched.

SYNTHETIC AND UNCALIBRATED. Unit of account: one Tier 1 ration = food, water and heat for one person for one
day (same unit as `benchmarks/sim_qa_30_seed_node_capacity.py`). The model card is `CHALLENGE1_MODEL_CARD.md`.

Daily order: (1) every citizen who owes a shift decides whether to work, seeing yesterday's participation;
(2) the village produces `min(target, shifts × rations per shift × overtime)`; (3) fatigue and the ladder are
updated; (4) `lexicographic_allocate` serves Tier 1 pro rata from reserve plus output.

Author: Kyberlex <kyberlex@proton.me>
License: AGPL-3.0-or-later
"""

"How a citizen relates to shifts. `CONTRIB_NOT_OWED`: children, the old and the ill."
@enum ContributionType CONTRIB_NOT_OWED=0 CONTRIB_CONDITIONAL=1 CONTRIB_UNCONDITIONAL=2 CONTRIB_FREE_RIDER=3

@agent struct Citizen(NoSpaceAgent)
    ctype::ContributionType
    hexaco_h::Float64
    camerer_k::Int
    fatigue::Float64
    missed_days::Int
    stage::LadderStage
    excused::Bool
    returned::Bool
    works_today::Bool
end

"""
    ReciprocityParams

All values are ASSUMPTIONS unless a source is given in `data/calibration_sources.md` §6.

- `able_share`: share of the population that owes shifts.
- `free_rider_share`, `unconditional_share`: shares of the able adults; the rest are conditional cooperators.
- `labour_slack`: Tier 1 rations produced per person per day if every able adult works one normal shift.
- `capacity_factor`: installed capacity in rations per person per day (land, water, energy), whatever the labour.
- `reserve_days` / `floor_days`: full reserve and the Art. 6.1.2 floor, in days of the population's rations.
- `shift_hours`: normal daily shift (15 h/week). `max_overtime_factor`: longest shift those working accept.
- `return_hazard`: daily chance that a citizen under measure 1, 2, 3 resumes a shift.
- `relapse_hazard`: daily chance that a returned free rider stops again.
- `always_work`: test switch, everyone who owes a shift works (deterministic limit).
"""
Base.@kwdef struct ReciprocityParams
    population::Int = 300
    able_share::Float64 = 0.8
    free_rider_share::Float64 = 0.2
    unconditional_share::Float64 = 0.15
    labour_slack::Float64 = 1.5
    capacity_factor::Float64 = 1.2
    reserve_days::Float64 = 180.0
    floor_days::Float64 = 30.0
    shift_hours::Float64 = 2.15
    max_overtime_factor::Float64 = 2.0
    hexaco_mean::Float64 = 3.1
    hexaco_sd::Float64 = 0.6
    camerer_tau::Float64 = 1.5
    return_hazard::NTuple{3, Float64} = (0.02, 0.05, 0.08)
    relapse_hazard::Float64 = 0.05
    always_work::Bool = false
    ladder::LadderParams = LadderParams()
    seed::Int = 1
end

mutable struct ReciprocityState
    params::ReciprocityParams
    rng::BeaconRNG
    n_able::Int
    ration_per_shift::Float64
    reserve::Float64
    trust::Float64
    day::Int
    pending_panel_hours::Float64
    panel_cases::Int
    burnout_excuses::Int
    first_ration_cut_day::Int      # 0 = never
    first_floor_breach_day::Int    # 0 = never
    total_output::Float64
    total_delivered::Float64
    total_spill::Float64
    history_alpha::Vector{Float64}
    history_reserve_days::Vector{Float64}
    history_participation::Vector{Float64}
    history_overtime::Vector{Float64}
end

# Standard normal (Box-Muller) and Poisson (inversion) on the version-independent BeaconRNG.
_beacon_normal!(r::BeaconRNG) = sqrt(-2.0 * log(1.0 - next_unit!(r))) * cos(2.0 * pi * next_unit!(r))
function _beacon_poisson!(r::BeaconRNG, lambda::Float64)
    u = next_unit!(r); k = 0; pk = exp(-lambda); acc = pk
    while u > acc && k < 50
        k += 1; pk *= lambda / k; acc += pk
    end
    return k
end

"""
    citizen_step!(a::Citizen, model)

Decision of one citizen for today's shift. Conditional cooperators use `civic_contribution_propensity` with
trust = yesterday's participation of the able adults; unconditional cooperators use trust = 1; free riders do
not work unless they have returned under the ladder. A citizen under a ladder measure may resume with the
daily `return_hazard` of that measure.
"""
function citizen_step!(a::Citizen, model)
    st = abmproperties(model); p = st.params
    a.works_today = false
    (a.ctype == CONTRIB_NOT_OWED || a.excused) && return nothing
    if p.always_work
        a.works_today = true
        return nothing
    end
    rng = st.rng
    prob = if a.ctype == CONTRIB_FREE_RIDER
        a.returned && next_unit!(rng) < p.relapse_hazard && (a.returned = false)
        a.returned ? 1.0 : 0.0
    else
        trust = a.ctype == CONTRIB_UNCONDITIONAL ? 1.0 : st.trust
        civic_contribution_propensity(PsychometricProfile(a.hexaco_h, a.camerer_k, a.fatigue), trust)
    end
    s = Int(a.stage)
    if s > 0 && next_unit!(rng) < p.return_hazard[s]
        a.works_today = true
        a.ctype == CONTRIB_FREE_RIDER && (a.returned = true)
        return nothing
    end
    a.works_today = next_unit!(rng) < prob
    return nothing
end

"""
    reciprocity_model_step!(model)

Village step after all decisions: production, fatigue, ladder, Tier 1 allocation, bookkeeping.
"""
function reciprocity_model_step!(model)
    st = abmproperties(model); p = st.params; lp = p.ladder
    n = Float64(p.population)
    workers = count(a -> a.works_today, allagents(model))

    # Production target: today's rations plus refilling the reserve, never above installed capacity.
    full_reserve = p.reserve_days * n
    target = min(p.capacity_factor * n, n + max(0.0, full_reserve - st.reserve))
    effective = max(0.0, workers - st.pending_panel_hours / p.shift_hours)
    st.pending_panel_hours = 0.0
    overtime = effective > 0 ? clamp(target / (effective * st.ration_per_shift), 1.0, p.max_overtime_factor) : 1.0
    output = min(target, effective * st.ration_per_shift * overtime)

    for a in allagents(model)
        a.ctype == CONTRIB_NOT_OWED && continue
        a.fatigue = update_agent_fatigue(a.fatigue, a.works_today ? p.shift_hours * overtime : 0.0)
        if a.excused
            a.fatigue <= lp.rested_fatigue && (a.excused = false)
            continue
        end
        if a.works_today
            a.missed_days = 0                       # ipso jure return (Art. 5.2.3)
        else
            a.missed_days += 1
            if mediation_panel_due(a.missed_days, lp)
                st.pending_panel_hours += lp.panel_hours_per_case
                st.panel_cases += 1
                if panel_finds_burnout(a.fatigue, lp)
                    a.excused = true; a.missed_days = 0
                    st.burnout_excuses += 1
                end
            end
        end
        a.stage = ladder_stage(a.missed_days, lp)
    end

    # Tier 1 for everyone, whatever their ladder stage; if short, everyone gets the same share of an equal need (Art. 1.3.5, simplified).
    available = st.reserve + output
    delivered = lexicographic_allocate(available, n, 0.0, 0.0).tier1
    new_reserve = min(full_reserve, available - delivered)
    st.total_output += output
    st.total_delivered += delivered
    st.total_spill += available - delivered - new_reserve
    st.reserve = new_reserve
    st.trust = st.n_able > 0 ? workers / st.n_able : 0.0
    st.day += 1
    alpha = delivered / n
    alpha < 1.0 - 1e-12 && st.first_ration_cut_day == 0 && (st.first_ration_cut_day = st.day)
    new_reserve < p.floor_days * n && st.first_floor_breach_day == 0 && (st.first_floor_breach_day = st.day)
    push!(st.history_alpha, alpha)
    push!(st.history_reserve_days, new_reserve / n)
    push!(st.history_participation, st.trust)
    push!(st.history_overtime, overtime)
    return nothing
end

"""
    initialize_reciprocity_abm(p::ReciprocityParams)

Builds the village. Type counts are exact (rounded shares of the able adults), so a run differs between seeds
only by the drawn traits and the daily decisions.
"""
function initialize_reciprocity_abm(p::ReciprocityParams)
    0.0 <= p.free_rider_share <= 1.0 || throw(ArgumentError("free_rider_share must lie in [0, 1]."))
    0.0 <= p.unconditional_share <= 1.0 || throw(ArgumentError("unconditional_share must lie in [0, 1]."))
    n_able = round(Int, p.able_share * p.population)
    n_free = round(Int, p.free_rider_share * n_able)
    n_uncond = min(round(Int, p.unconditional_share * n_able), n_able - n_free)
    ration_per_shift = n_able > 0 ? p.labour_slack * p.population / n_able : 0.0
    st = ReciprocityState(p, BeaconRNG(p.seed), n_able, ration_per_shift, p.reserve_days * p.population, 1.0, 0,
                          0.0, 0, 0, 0, 0, 0.0, 0.0, 0.0, Float64[], Float64[], Float64[], Float64[])
    model = StandardABM(Citizen; properties = st, agent_step! = citizen_step!, model_step! = reciprocity_model_step!)
    for i in 1:p.population
        ctype = i > n_able ? CONTRIB_NOT_OWED :
                i <= n_free ? CONTRIB_FREE_RIDER :
                i <= n_free + n_uncond ? CONTRIB_UNCONDITIONAL : CONTRIB_CONDITIONAL
        h = clamp(p.hexaco_mean + p.hexaco_sd * _beacon_normal!(st.rng), 1.0, 5.0)
        k = min(3, _beacon_poisson!(st.rng, p.camerer_tau))
        add_agent!(model; ctype = ctype, hexaco_h = h, camerer_k = k, fatigue = 0.0, missed_days = 0,
                   stage = LADDER_COMPLIANT, excused = false, returned = false, works_today = false)
    end
    return model
end

"""
    run_reciprocity_model(p::ReciprocityParams; days::Int = 730)

Runs one village and returns the two collapse signals (`0` = never within the horizon), summary numbers,
the conservation residual (rations) and the model.
"""
function run_reciprocity_model(p::ReciprocityParams; days::Int = 730)
    model = initialize_reciprocity_abm(p)
    step!(model, days)
    st = abmproperties(model)
    start_reserve = p.reserve_days * p.population
    residual = start_reserve + st.total_output - st.total_delivered - st.total_spill - st.reserve
    late = max(1, days - 89):days
    return (first_ration_cut_day = st.first_ration_cut_day, first_floor_breach_day = st.first_floor_breach_day,
            min_alpha = minimum(st.history_alpha), final_reserve_days = st.reserve / p.population,
            late_participation = sum(st.history_participation[late]) / length(late),
            late_overtime = sum(st.history_overtime[late]) / length(late), panel_cases = st.panel_cases,
            burnout_excuses = st.burnout_excuses, conservation_residual = residual, model = model)
end
