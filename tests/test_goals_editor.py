import unittest
import streamlit as st
from firecalc.calculations import goal_future_cost, monthly_sip_for_target
from app import on_goals_data_editor_change


class TestGoalsDataEditorSync(unittest.TestCase):
    def setUp(self):
        st.session_state.clear()
        st.session_state.goals = [
            {
                "name": "Emergency Fund",
                "category": "Emergency Fund",
                "beneficiary": "Family",
                "cost": 600000,
                "years": 1,
                "inflation": 0.06,
                "return": 0.07,
            },
            {
                "name": "Child Education",
                "category": "Education",
                "beneficiary": "Child",
                "cost": 2500000,
                "years": 10,
                "inflation": 0.08,
                "return": 0.10,
            },
        ]
        st.session_state["goals_data_editor"] = {}

    def test_edit_cell_immediate_sync(self):
        # User edits row 0: Cost Today from 600000 to 900000
        st.session_state["goals_data_editor"] = {
            "edited_rows": {"0": {"Cost Today (₹)": 900000}},
            "added_rows": [],
            "deleted_rows": [],
        }

        on_goals_data_editor_change()

        # Check that session state updated immediately
        self.assertEqual(st.session_state.goals[0]["cost"], 900000)

        # Check calculated future cost immediately reflects the new cost
        expected_fc = goal_future_cost(900000, 1, 0.06)
        self.assertAlmostEqual(
            goal_future_cost(
                st.session_state.goals[0]["cost"],
                st.session_state.goals[0]["years"],
                st.session_state.goals[0]["inflation"],
            ),
            expected_fc,
            places=2,
        )

    def test_edit_timeline_and_inflation(self):
        # User edits row 1: Timeline from 10 to 12 yrs, Return from 10% to 11%
        st.session_state["goals_data_editor"] = {
            "edited_rows": {"1": {"Timeline (Yrs)": 12, "Return (%)": 11.0}},
            "added_rows": [],
            "deleted_rows": [],
        }

        on_goals_data_editor_change()

        self.assertEqual(st.session_state.goals[1]["years"], 12)
        self.assertAlmostEqual(st.session_state.goals[1]["return"], 0.11, places=3)

    def test_add_and_delete_rows(self):
        # User adds a row and deletes row 0
        st.session_state["goals_data_editor"] = {
            "edited_rows": {},
            "added_rows": [
                {
                    "Goal Name": "Europe Trip",
                    "Category": "Vacation",
                    "Beneficiary": "Self",
                    "Cost Today (₹)": 400000,
                    "Timeline (Yrs)": 3,
                    "Inflation (%)": 7.0,
                    "Return (%)": 8.0,
                }
            ],
            "deleted_rows": [0],
        }

        on_goals_data_editor_change()

        # Row 0 (Emergency Fund) was deleted, Education remains, and Europe Trip was added
        self.assertEqual(len(st.session_state.goals), 2)
        self.assertEqual(st.session_state.goals[0]["name"], "Child Education")
        self.assertEqual(st.session_state.goals[1]["name"], "Europe Trip")
        self.assertEqual(st.session_state.goals[1]["cost"], 400000)


if __name__ == "__main__":
    unittest.main()

