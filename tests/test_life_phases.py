import unittest

from firecalc.calculations import (
    Expense,
    LifePhase,
    phased_annual_expense,
    phased_earliest_fire_age_trajectory,
    phased_expense_breakdown_at_age,
    phased_required_swp_corpus,
    project_phased_monthly_swp,
    required_monthly_swp_corpus,
)
from firecalc.india_presets import (
    build_life_phases_from_config,
    default_life_phase_config,
)


class TestLifePhases(unittest.TestCase):
    def test_phased_expense_breakdown_and_floor(self):
        base = [Expense("Living", 50000, "monthly", True, 0.06)]
        phases = [
            LifePhase("School", start_age=35, end_age=45, monthly_amount=20000, annual_inflation=0.10, category_group="Children & Education"),
            LifePhase("Loan Freed", start_age=45, end_age=80, monthly_amount=-30000, annual_inflation=0.0, category_group="Loan / EMI Freed"),
            LifePhase("Disabled Phase", start_age=35, end_age=50, monthly_amount=99999, annual_inflation=0.06, category_group="Other", enabled=False),
        ]
        # At age 35 (year 0): base 6L + school 2.4L = 8.4L
        bd_35 = phased_expense_breakdown_at_age(base, phases, current_age=35, target_age=35, general_inflation=0.06)
        self.assertAlmostEqual(bd_35["Base Couple"], 600000.0)
        self.assertAlmostEqual(bd_35["Children & Education"], 240000.0)
        self.assertNotIn("Other", bd_35)
        self.assertAlmostEqual(
            phased_annual_expense(base, phases, current_age=35, target_age=35, general_inflation=0.06),
            840000.0,
        )

        # At age 45 (year 10): school ended, loan freed (-3.6L nominal)
        bd_45 = phased_expense_breakdown_at_age(base, phases, current_age=35, target_age=45, general_inflation=0.06)
        self.assertAlmostEqual(bd_45["Loan / EMI Freed"], -360000.0)
        self.assertNotIn("Children & Education", bd_45)

        # Floor at zero if negative phase exceeds base
        huge_drop = [LifePhase("Huge Drop", start_age=35, end_age=50, monthly_amount=-100000, annual_inflation=0.0)]
        self.assertEqual(
            phased_annual_expense(base, huge_drop, current_age=35, target_age=35, general_inflation=0.06),
            0.0,
        )

    def test_build_life_phases_from_config(self):
        cfg = default_life_phase_config()
        cfg["enable_children"] = True
        cfg["num_children"] = 1
        cfg["children"] = [{
            "name": "Aarav",
            "age": -2,  # Planned in 2 years
            "school_type": "Private (South India)",
            "college_stream": "Engineering / Tech (Private)",
            "edu_inflation_pct": 10.0,
        }]
        cfg["enable_medical"] = True
        cfg["enable_loan_transition"] = True
        phases = build_life_phases_from_config(cfg, current_age=32, retirement_age=50)
        groups = {p.category_group for p in phases}
        self.assertIn("Children & Education", groups)
        self.assertIn("Medical (50+)", groups)
        self.assertIn("Loan / EMI Freed", groups)
        # Future child at age -2 starts infant phase at parent age 34
        child_phases = [p for p in phases if p.category_group == "Children & Education"]
        self.assertEqual(min(p.start_age for p in child_phases), 34)
        self.assertEqual(max(p.end_age for p in child_phases), 57)

    def test_phased_corpus_covers_swp_and_exceeds_flat(self):
        base = [Expense("Couple", 60000, "monthly", True, 0.06)]
        phases = [
            LifePhase("College", start_age=45, end_age=53, monthly_amount=40000, annual_inflation=0.10, category_group="Children & Education"),
            LifePhase("Medical 60+", start_age=60, end_age=85, monthly_amount=15000, annual_inflation=0.11, category_group="Medical (50+)"),
        ]
        flat_corpus = required_monthly_swp_corpus(
            [(60000 * (1.06 ** 10), 0.06)],
            annual_return=0.08,
            months=30 * 12,
            annual_ltcg_exemption=125000,
            ltcg_tax_rate=0.125,
            starting_cost_basis_fraction=0.6,
        )
        phased_corpus = phased_required_swp_corpus(
            base_expenses=base,
            phases=phases,
            current_age=35,
            retirement_age=45,
            annual_return=0.08,
            general_inflation=0.06,
            retirement_years=30,
            annual_ltcg_exemption=125000,
            ltcg_tax_rate=0.125,
            starting_cost_basis_fraction=0.6,
        )
        self.assertGreater(phased_corpus, flat_corpus)

        swp_rows = project_phased_monthly_swp(
            starting_balance=phased_corpus,
            base_expenses=base,
            phases=phases,
            current_age=35,
            retirement_age=45,
            annual_return=0.08,
            general_inflation=0.06,
            retirement_years=30,
            annual_ltcg_exemption=125000,
            ltcg_tax_rate=0.125,
            starting_cost_basis_fraction=0.6,
        )
        self.assertEqual(len(swp_rows), 30 * 12)
        self.assertTrue(all(row.shortfall <= 0.05 for row in swp_rows))

    def test_phased_earliest_fire_age_trajectory(self):
        base = [Expense("Couple", 60000, "monthly", True, 0.06)]
        phases = [
            LifePhase("Kids Edu", start_age=40, end_age=58, monthly_amount=50000, annual_inflation=0.10, category_group="Children & Education"),
        ]
        fire_no_phases, _ = phased_earliest_fire_age_trajectory(
            current_age=32,
            max_retirement_age=65,
            current_portfolio=3000000,
            monthly_sip=100000,
            annual_lump_sum=0.0,
            annual_step_up=0.05,
            pre_return=0.11,
            post_return=0.08,
            base_expenses=base,
            phases=[],
            general_inflation=0.06,
            lifestyle_pct=100.0,
            retirement_years=30,
        )
        fire_with_phases, _ = phased_earliest_fire_age_trajectory(
            current_age=32,
            max_retirement_age=65,
            current_portfolio=3000000,
            monthly_sip=100000,
            annual_lump_sum=0.0,
            annual_step_up=0.05,
            pre_return=0.11,
            post_return=0.08,
            base_expenses=base,
            phases=phases,
            general_inflation=0.06,
            lifestyle_pct=100.0,
            retirement_years=30,
        )
        self.assertIsNotNone(fire_no_phases)
        self.assertIsNotNone(fire_with_phases)
        self.assertGreaterEqual(fire_with_phases, fire_no_phases)


if __name__ == "__main__":
    unittest.main()
