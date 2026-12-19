using Test
using Simone
using Agents: allagents

@testset "Art. 5.2.2 ladder and challenge 1 model" begin
    lp = LadderParams()

    # Ladder state machine: order of measures and ipso jure return
    @test ladder_stage(0, lp) == LADDER_COMPLIANT
    @test ladder_stage(lp.days_to_mediation - 1, lp) == LADDER_COMPLIANT
    @test ladder_stage(lp.days_to_mediation, lp) == LADDER_MEDIATION
    @test ladder_stage(lp.days_to_tier3_exclusion, lp) == LADDER_TIER3_EXCLUDED
    @test ladder_stage(lp.days_to_floor_area + 500, lp) == LADDER_FLOOR_AREA_REASSIGNED
    @test ladder_stage(1000, LadderParams(enabled = false)) == LADDER_COMPLIANT
    @test_throws ArgumentError ladder_stage(-1, lp)

    # Invariants of Art. 5.2.1 and 5.2.3 at every stage
    for stage in instances(LadderStage)
        @test ladder_tier1_entitlement(stage) == 1.0
        @test ladder_sortition_eligible(stage) == true
    end
    @test ladder_tier3_access(LADDER_MEDIATION) == true
    @test ladder_tier3_access(LADDER_TIER3_EXCLUDED) == false
    @test mediation_panel_due(lp.days_to_mediation, lp) && !mediation_panel_due(lp.days_to_mediation + 1, lp)
    @test panel_finds_burnout(0.7, lp) && !panel_finds_burnout(0.1, lp)

    # Deterministic limit: everyone who owes a shift works, labour exceeds capacity, the reserve stays full
    full = run_reciprocity_model(ReciprocityParams(free_rider_share = 0.0, always_work = true); days = 120)
    @test full.first_ration_cut_day == 0 && full.first_floor_breach_day == 0
    @test full.min_alpha == 1.0
    @test full.final_reserve_days ≈ 180.0
    @test full.late_participation ≈ 1.0
    @test full.late_overtime ≈ 1.0

    # Deterministic limit: nobody owes a shift, the reserve feeds everyone for exactly reserve_days
    none = run_reciprocity_model(ReciprocityParams(able_share = 0.0, reserve_days = 40.0, floor_days = 30.0); days = 60)
    @test none.first_floor_breach_day == 11      # 40 - 11 = 29 days left, below the 30-day floor
    @test none.first_ration_cut_day == 41        # day 41 finds an empty reserve
    @test none.min_alpha == 0.0

    # Stocks are conserved; same seed gives the same run; another seed differs
    p = ReciprocityParams(free_rider_share = 0.6, ladder = LadderParams(enabled = false), seed = 7)
    a = run_reciprocity_model(p; days = 400)
    b = run_reciprocity_model(p; days = 400)
    c = run_reciprocity_model(ReciprocityParams(free_rider_share = 0.6, ladder = LadderParams(enabled = false), seed = 8); days = 400)
    @test abs(a.conservation_residual) < 1e-6
    @test a.final_reserve_days == b.final_reserve_days && a.late_participation == b.late_participation
    @test a.late_participation != c.late_participation
    @test 0.0 <= a.min_alpha <= 1.0

    # Type counts are exact, and no ladder stage changes what a citizen receives
    r = run_reciprocity_model(ReciprocityParams(free_rider_share = 0.25, unconditional_share = 0.15, seed = 3); days = 200)
    agents = collect(allagents(r.model))
    @test count(x -> x.ctype == CONTRIB_NOT_OWED, agents) == 60
    @test count(x -> x.ctype == CONTRIB_FREE_RIDER, agents) == 60
    @test count(x -> x.ctype == CONTRIB_UNCONDITIONAL, agents) == 36
    @test any(x -> x.stage != LADDER_COMPLIANT, agents)    # the ladder is in use in this run
    @test r.min_alpha == 1.0                               # yet every person received full Tier 1
    @test all(x -> 0.0 <= x.fatigue <= 1.0 && 1.0 <= x.hexaco_h <= 5.0, agents)
    @test r.panel_cases > 0

    # Without the ladder nobody is ever at a stage and no panel sits
    off = run_reciprocity_model(ReciprocityParams(free_rider_share = 0.25, ladder = LadderParams(enabled = false)); days = 200)
    @test off.panel_cases == 0
    @test all(x -> x.stage == LADDER_COMPLIANT, allagents(off.model))
    @test off.late_participation < r.late_participation
end
