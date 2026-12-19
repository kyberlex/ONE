"""
    layer3_reciprocity_ladder.jl

Layer 3: the reciprocity ladder of Constitution Art. 5.2.2 and 5.2.3 as a small state machine.

The ladder follows the master text, not the four-stage ladder of `simone-specs.md`:
  1. accompaniment before a Local Mediation Panel of 3 citizens, which assesses burnout or hidden disability;
  2. exclusion from Tier 3 commons (surplus fabrication, advanced computing, inter-basin transit);
  3. reassignment of dwelling floor area above the Tier 1 shelter baseline.
Invariants (Art. 5.2.1, 5.2.3): no stage reduces Tier 1, no stage touches sortition eligibility or political
rights, and full standing returns *ipso jure* at the first resumed shift.

The constitution gives no delays between stages. The day counts below are ASSUMPTIONS of the model.

Author: Kyberlex <kyberlex@proton.me>
License: AGPL-3.0-or-later
"""

"Stages of the Art. 5.2.2 ladder. The integer value is the number of measures in force."
@enum LadderStage LADDER_COMPLIANT=0 LADDER_MEDIATION=1 LADDER_TIER3_EXCLUDED=2 LADDER_FLOOR_AREA_REASSIGNED=3

"""
    LadderParams

- `enabled`: `false` switches the ladder off (every citizen stays `LADDER_COMPLIANT`).
- `days_to_mediation`, `days_to_tier3_exclusion`, `days_to_floor_area`: consecutive unexcused missed shifts
  (days) after which each measure starts. ASSUMED; the constitution says only "systematically refuses".
- `burnout_excuse_fatigue`: fatigue at or above which the Mediation Panel finds burnout (medical cause). The
  citizen is then excused from shifts until rested; no measure applies. ASSUMED.
- `rested_fatigue`: fatigue at or below which an excused citizen owes shifts again. ASSUMED.
- `panel_hours_per_case`: civic hours spent by the panel of 3 on one case, taken from productive labour. ASSUMED.
"""
Base.@kwdef struct LadderParams
    enabled::Bool = true
    days_to_mediation::Int = 14
    days_to_tier3_exclusion::Int = 28
    days_to_floor_area::Int = 56
    burnout_excuse_fatigue::Float64 = 0.6
    rested_fatigue::Float64 = 0.2
    panel_hours_per_case::Float64 = 6.0
end

"""
    ladder_stage(missed_days::Integer, p::LadderParams)

Stage reached after `missed_days` consecutive unexcused missed shifts. A resumed shift resets the count to zero,
so `ladder_stage(0, p) == LADDER_COMPLIANT` is the *ipso jure* return of Art. 5.2.3.
"""
function ladder_stage(missed_days::Integer, p::LadderParams)
    missed_days >= 0 || throw(ArgumentError("missed_days must be non-negative."))
    p.enabled || return LADDER_COMPLIANT
    missed_days >= p.days_to_floor_area && return LADDER_FLOOR_AREA_REASSIGNED
    missed_days >= p.days_to_tier3_exclusion && return LADDER_TIER3_EXCLUDED
    missed_days >= p.days_to_mediation && return LADDER_MEDIATION
    return LADDER_COMPLIANT
end

"Fraction of the Tier 1 baseline a citizen is entitled to at any ladder stage: always 1 (Art. 5.2.1)."
ladder_tier1_entitlement(::LadderStage) = 1.0

"Sortition eligibility at any ladder stage: always `true` (Art. 5.2.3)."
ladder_sortition_eligible(::LadderStage) = true

"Tier 3 commons access: lost from the second measure on, restored at the first resumed shift."
ladder_tier3_access(stage::LadderStage) = Int(stage) < Int(LADDER_TIER3_EXCLUDED)

"Whether the Mediation Panel meets on this day for a citizen with `missed_days` consecutive missed shifts."
mediation_panel_due(missed_days::Integer, p::LadderParams) = p.enabled && missed_days == p.days_to_mediation

"Whether the panel finds burnout and excuses the citizen (no measure applies while excused)."
panel_finds_burnout(fatigue::Real, p::LadderParams) = Float64(fatigue) >= p.burnout_excuse_fatigue
