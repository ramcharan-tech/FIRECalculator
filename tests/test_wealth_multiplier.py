import unittest
from firecalc.calculations import wealth_multiplier_table


class TestWealthMultiplier(unittest.TestCase):
    def test_baseline_multipliers(self):
        # 12% CAGR for 10 years
        # Lump sum = (1 + 0.12)^10 = 3.1058
        rows = wealth_multiplier_table(12.0, periods=[10], target_year=25)
        self.assertEqual(len(rows), 1)
        r10 = rows[0]
        self.assertAlmostEqual(r10["_lump_num"], (1.12 ** 10), places=3)
        self.assertEqual(r10["Lump Sum"], f"{1.12 ** 10:.2f}×")

    def test_combined_lump_sum_and_sip_same_start(self):
        # Current Age 30, Target 55 (25 yrs), 12% CAGR
        # Lump Sum: 5,00,000 at Age 30
        # SIP: 25,000/mo starting Age 30
        rows = wealth_multiplier_table(
            cagr_pct=12.0,
            periods=[5, 10, 25],
            target_year=25,
            current_age=30,
            lump_sum_amount=500000.0,
            lump_sum_age=30,
            monthly_sip=25000.0,
            sip_start_age=30,
            annual_step_up_pct=0.0,
        )
        self.assertEqual(len(rows), 3)

        # Year 5 (Age 35):
        # Invested: 5,00,000 + 60 * 25,000 = 5,00,000 + 15,00,000 = 20,00,000
        r5 = rows[0]
        self.assertEqual(r5["_total_invested_num"], 2000000.0)
        self.assertGreater(r5["_combined_mult_num"], r5["_sip_num"])
        self.assertLess(r5["_combined_mult_num"], r5["_lump_num"])
        self.assertAlmostEqual(
            r5["_portfolio_value_num"] / r5["_total_invested_num"],
            r5["_combined_mult_num"],
            places=3,
        )

        # Year 25 (Age 55):
        # Invested: 5,00,000 + 300 * 25,000 = 5,00,000 + 75,00,000 = 80,00,000
        r25 = rows[2]
        self.assertEqual(r25["_total_invested_num"], 8000000.0)
        self.assertGreater(r25["_portfolio_value_num"], 50000000.0)  # > 5 Crore
        self.assertGreater(r25["_combined_mult_num"], 7.0)

    def test_delayed_sip_start(self):
        # Lump Sum at Age 30 (5L), but SIP (20k) starts at Age 35
        rows = wealth_multiplier_table(
            cagr_pct=12.0,
            periods=[5, 10],
            target_year=25,
            current_age=30,
            lump_sum_amount=500000.0,
            lump_sum_age=30,
            monthly_sip=20000.0,
            sip_start_age=35,
            annual_step_up_pct=0.0,
        )
        r5 = rows[0]
        # At year 5 (Age 35), SIP has not started yet; only lump sum is invested
        self.assertEqual(r5["_total_invested_num"], 500000.0)
        self.assertEqual(r5["_sip_inv_num"], 0.0)

        # At year 10 (Age 40), 5 years of SIP have been made (60 * 20,000 = 12,00,000)
        r10 = rows[1]
        self.assertEqual(r10["_sip_inv_num"], 1200000.0)
        self.assertEqual(r10["_total_invested_num"], 1700000.0)
        self.assertGreater(r10["_combined_mult_num"], 1.5)

    def test_annual_step_up(self):
        # 10% annual step-up increases total invested and portfolio
        rows_no_step = wealth_multiplier_table(
            cagr_pct=12.0,
            periods=[10],
            current_age=30,
            lump_sum_amount=500000.0,
            monthly_sip=20000.0,
            annual_step_up_pct=0.0,
        )
        rows_with_step = wealth_multiplier_table(
            cagr_pct=12.0,
            periods=[10],
            current_age=30,
            lump_sum_amount=500000.0,
            monthly_sip=20000.0,
            annual_step_up_pct=10.0,
        )
        self.assertGreater(
            rows_with_step[0]["_total_invested_num"],
            rows_no_step[0]["_total_invested_num"],
        )
        self.assertGreater(
            rows_with_step[0]["_portfolio_value_num"],
            rows_no_step[0]["_portfolio_value_num"],
        )


if __name__ == "__main__":
    unittest.main()

