import unittest
from firecalc.calculations import (
    invested_principal_at_year,
    cost_basis_fraction,
    project_portfolio,
    required_monthly_swp_corpus,
    earliest_fire_age_trajectory,
    goal_future_cost,
    monthly_sip_for_target,
    required_sip_for_corpus,
)


class TestFireCalculations(unittest.TestCase):
    def test_invested_principal_at_year(self):
        # 50L initial, 1.5L/mo for 9 years (108 months) without step-up or lump sum
        # 50,00,000 + 108 * 1,50,000 = 50,00,000 + 1,62,00,000 = 2,12,00,000
        p = invested_principal_at_year(5000000, 150000, 9, 0.0, 0.0)
        self.assertEqual(p, 21200000.0)

    def test_cost_basis_fraction(self):
        self.assertEqual(cost_basis_fraction(21200000, 39546499), 21200000 / 39546499)
        self.assertEqual(cost_basis_fraction(0, 1000), 0.0)
        self.assertEqual(cost_basis_fraction(2000, 1000), 1.0)
        self.assertEqual(cost_basis_fraction(1000, 0), 1.0)

    def test_earliest_fire_age_trajectory_with_tax(self):
        # Using the application defaults:
        # Age 31 -> Target 56
        # Portfolio 50L, SIP 1.5L, 11% pre-return, 9% post-return, 6% inflation, 1L/mo expense, 25yr retirement
        # 1.25L exemption, 12.5% tax
        fire_age, rows = earliest_fire_age_trajectory(
            current_age=31,
            max_retirement_age=56,
            current_portfolio=5000000,
            monthly_sip=150000,
            annual_lump_sum=0.0,
            annual_step_up=0.0,
            pre_return=0.11,
            post_return=0.09,
            expense_streams_now=[(100000, 0.06)],
            lifestyle_pct=100,
            retirement_years=25,
            annual_ltcg_exemption=125000,
            ltcg_tax_rate=0.125,
        )
        self.assertEqual(fire_age, 41)

        # Verify age 40 is short and age 41 is funded
        row_40 = next(r for r in rows if r.age == 40)
        row_41 = next(r for r in rows if r.age == 41)

        self.assertLess(row_40.projected_portfolio, row_40.corpus_needed)
        self.assertLess(row_40.coverage_pct, 100.0)
        self.assertGreaterEqual(row_41.projected_portfolio, row_41.corpus_needed)
        self.assertGreaterEqual(row_41.coverage_pct, 100.0)

    def test_goal_calculations(self):
        # 10L today, 10 years, 6% inflation
        fc = goal_future_cost(1000000, 10, 0.06)
        self.assertAlmostEqual(fc, 1000000 * (1.06 ** 10), places=2)

        # Monthly SIP needed to reach 10L in 10 years at 8% annual return
        sip = monthly_sip_for_target(1000000, 10, 0.08)
        self.assertGreater(sip, 0)
        self.assertLess(sip, 1000000 / 120)  # Compounding requires less than simple division

    def test_required_sip_for_corpus(self):
        # 1. Exact round-trip with existing portfolio, lump sum, and step-up
        target = 50000000  # 5 Cr
        sip = required_sip_for_corpus(
            target_corpus=target,
            current_balance=5000000,
            years=15,
            annual_return=0.12,
            annual_step_up=0.08,
            annual_lump_sum=200000,
        )
        self.assertIsNotNone(sip)
        self.assertGreater(sip, 0.0)
        projected = project_portfolio(5000000, sip, 15, 0.12, 0.08, 200000)
        self.assertAlmostEqual(projected, target, places=2)

        # 2. Existing portfolio already covers target -> 0.0
        sip_zero = required_sip_for_corpus(
            target_corpus=10000000,
            current_balance=5000000,
            years=10,
            annual_return=0.12,
        )
        self.assertEqual(sip_zero, 0.0)

        # 3. 0 years with shortfall -> None; 0 years already funded -> 0.0
        self.assertIsNone(required_sip_for_corpus(1000000, 500000, 0, 0.10))
        self.assertEqual(required_sip_for_corpus(1000000, 1000000, 0, 0.10), 0.0)


if __name__ == "__main__":
    unittest.main()

