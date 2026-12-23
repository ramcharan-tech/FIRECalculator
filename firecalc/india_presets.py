"""India-specific presets, expense baskets, statutory instruments, and benchmark assumptions."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

PRESETS_JSON_PATH = Path(__file__).resolve().parent.parent / "firecalc_presets.json"


def load_presets_from_json() -> tuple[dict[str, dict[str, Any]], list[dict[str, Any]]]:
    """Load expense and goal presets from external JSON file with fallback."""
    if PRESETS_JSON_PATH.exists():
        try:
            data = json.loads(PRESETS_JSON_PATH.read_text(encoding="utf-8"))
            exp_presets = data.get("expense_presets", {})
            goal_presets = data.get("goal_presets", [])
            if isinstance(exp_presets, dict) and isinstance(goal_presets, list):
                return exp_presets, goal_presets
        except Exception:
            pass
    # Fallback default presets
    return {}, []


def get_indian_expense_presets() -> dict[str, dict[str, Any]]:
    """Get active expense presets from JSON file (reloads dynamically)."""
    exp, _ = load_presets_from_json()
    return exp or INDIAN_EXPENSE_PRESETS_FALLBACK


def get_indian_goal_presets() -> list[dict[str, Any]]:
    """Get active goal presets from JSON file (reloads dynamically)."""
    _, goals = load_presets_from_json()
    return goals or INDIAN_GOAL_PRESETS_FALLBACK


# Fallback presets if JSON file is missing or unreadable
INDIAN_EXPENSE_PRESETS_FALLBACK: dict[str, dict[str, Any]] = {
    "Tier-1 Metro Family (4 Members - Renting)": {
        "description": "Family of 4 living in Bengaluru, Mumbai, NCR, or Hyderabad in rented accommodation.",
        "expenses": [
            {"category": "House Rent & Maintenance", "amount": 42000, "frequency": "monthly", "essential": True, "annual_inflation": 0.07},
            {"category": "Groceries, Milk & Vegetables", "amount": 25000, "frequency": "monthly", "essential": True, "annual_inflation": 0.06},
            {"category": "Children School Fees & Coaching", "amount": 200000, "frequency": "yearly", "essential": True, "annual_inflation": 0.10},
            {"category": "Maid / Cook / House Help", "amount": 8000, "frequency": "monthly", "essential": True, "annual_inflation": 0.07},
            {"category": "Utilities (Electricity, Gas, WiFi)", "amount": 6500, "frequency": "monthly", "essential": True, "annual_inflation": 0.05},
            {"category": "Health Insurance (Family Floater)", "amount": 35000, "frequency": "yearly", "essential": True, "annual_inflation": 0.12},
            {"category": "Routine Medical & Pharmacy", "amount": 4000, "frequency": "monthly", "essential": True, "annual_inflation": 0.10},
            {"category": "Car Fuel & Maintenance", "amount": 8500, "frequency": "monthly", "essential": False, "annual_inflation": 0.06},
            {"category": "Dining Out, Swiggy/Zomato & Movies", "amount": 10000, "frequency": "monthly", "essential": False, "annual_inflation": 0.06},
            {"category": "Annual Vacation & Festive Travel", "amount": 150000, "frequency": "yearly", "essential": False, "annual_inflation": 0.08},
            {"category": "Clothing & Festival Shopping", "amount": 60000, "frequency": "yearly", "essential": False, "annual_inflation": 0.06},
            {"category": "Car Purchase / Replacement", "amount": 1500000, "frequency": "one-time", "replacement_years": 15, "essential": False, "annual_inflation": 0.06},
            {"category": "Electronics & Appliance Replacement", "amount": 100000, "frequency": "one-time", "replacement_years": 4, "essential": False, "annual_inflation": 0.05},
        ],
    },
    "Tier-2 City Household (Self-Owned Home)": {
        "description": "Family living in cities like Pune, Jaipur, Kochi, Coimbatore with own house (no rent).",
        "expenses": [
            {"category": "Property Tax & Home Maintenance", "amount": 30000, "frequency": "yearly", "essential": True, "annual_inflation": 0.05},
            {"category": "Groceries, Milk & Provisions", "amount": 18000, "frequency": "monthly", "essential": True, "annual_inflation": 0.06},
            {"category": "Children School & College", "amount": 120000, "frequency": "yearly", "essential": True, "annual_inflation": 0.09},
            {"category": "Utilities (Power, Water, LPG, Internet)", "amount": 4500, "frequency": "monthly", "essential": True, "annual_inflation": 0.05},
            {"category": "Health Insurance Super Top-up", "amount": 25000, "frequency": "yearly", "essential": True, "annual_inflation": 0.12},
            {"category": "Routine Medical Out-of-Pocket", "amount": 3000, "frequency": "monthly", "essential": True, "annual_inflation": 0.10},
            {"category": "Fuel & Two-Wheeler / Car Upkeep", "amount": 5000, "frequency": "monthly", "essential": False, "annual_inflation": 0.06},
            {"category": "Leisure, Dining & Entertainment", "amount": 6000, "frequency": "monthly", "essential": False, "annual_inflation": 0.06},
            {"category": "Annual Pilgrimage & Family Trips", "amount": 80000, "frequency": "yearly", "essential": False, "annual_inflation": 0.07},
            {"category": "Gold / Jewellery for Festivals", "amount": 60000, "frequency": "yearly", "essential": False, "annual_inflation": 0.08},
            {"category": "Car Purchase / Replacement", "amount": 1200000, "frequency": "one-time", "replacement_years": 15, "essential": False, "annual_inflation": 0.06},
            {"category": "Two-Wheeler / Scooter Replacement", "amount": 100000, "frequency": "one-time", "replacement_years": 8, "essential": False, "annual_inflation": 0.06},
            {"category": "Home Appliance & White Goods", "amount": 80000, "frequency": "one-time", "replacement_years": 5, "essential": False, "annual_inflation": 0.05},
        ],
    },
    "Young Tech Professional (Single / DINK in Metro)": {
        "description": "Single or Double Income No Kids couple starting their FIRE journey in Bangalore or Hyderabad.",
        "expenses": [
            {"category": "Co-living / Flat Rent & Maintenance", "amount": 32000, "frequency": "monthly", "essential": True, "annual_inflation": 0.07},
            {"category": "Groceries & Instant Delivery (Blinkit/Zepto)", "amount": 14000, "frequency": "monthly", "essential": True, "annual_inflation": 0.06},
            {"category": "Cook & Domestic Maid", "amount": 6000, "frequency": "monthly", "essential": True, "annual_inflation": 0.07},
            {"category": "Cab Aggregators (Uber/Ola/Namma Yatri)", "amount": 6000, "frequency": "monthly", "essential": True, "annual_inflation": 0.06},
            {"category": "Personal Health & Term Insurance", "amount": 22000, "frequency": "yearly", "essential": True, "annual_inflation": 0.10},
            {"category": "Weekend Brunches, Cafes & Pubs", "amount": 12000, "frequency": "monthly", "essential": False, "annual_inflation": 0.07},
            {"category": "Gym, Badminton & Wellness", "amount": 3000, "frequency": "monthly", "essential": False, "annual_inflation": 0.05},
            {"category": "Weekend Getaways & Annual International Trip", "amount": 180000, "frequency": "yearly", "essential": False, "annual_inflation": 0.08},
            {"category": "Car Purchase / Replacement", "amount": 1400000, "frequency": "one-time", "replacement_years": 15, "essential": False, "annual_inflation": 0.06},
            {"category": "Gadgets, Phone & Tech Upgrades", "amount": 120000, "frequency": "one-time", "replacement_years": 3, "essential": False, "annual_inflation": 0.04},
        ],
    },
}

INDIAN_GOAL_PRESETS_FALLBACK: list[dict[str, Any]] = [
    {
        "name": "Undergraduate B.Tech / Private University",
        "category": "Education",
        "cost": 1800000,
        "years": 12,
        "inflation": 0.10,
        "return": 0.11,
        "beneficiary": "Child",
        "description": "4-year engineering/private university tuition & hostel in India with 10% educational inflation.",
    },
    {
        "name": "Overseas Master's Degree (US / Europe)",
        "category": "Education",
        "cost": 6500000,
        "years": 15,
        "inflation": 0.08,
        "return": 0.12,
        "beneficiary": "Child",
        "description": "Tuition, living expenses, and currency depreciation impact for a 2-year overseas MS/MBA.",
    },
    {
        "name": "MBBS Medical Seat (Private / Deemed)",
        "category": "Education",
        "cost": 8000000,
        "years": 14,
        "inflation": 0.11,
        "return": 0.12,
        "beneficiary": "Child",
        "description": "Full course fees, clinical training, and hostel at private Indian medical colleges.",
    },
    {
        "name": "Indian Wedding Celebration",
        "category": "Other",
        "cost": 2500000,
        "years": 16,
        "inflation": 0.08,
        "return": 0.10,
        "beneficiary": "Child / Family",
        "description": "Venue, catering, decor, and ceremonies over 3 days.",
    },
    {
        "name": "Gold / Jewellery Accumulation",
        "category": "Gold / jewellery",
        "cost": 1000000,
        "years": 10,
        "inflation": 0.07,
        "return": 0.08,
        "beneficiary": "Family",
        "description": "Purchase of physical gold/Sovereign Gold Bonds for long-term family milestone.",
    },
    {
        "name": "Home Down Payment (20% of 1.2 Crore flat)",
        "category": "Home upgrade",
        "cost": 2400000,
        "years": 5,
        "inflation": 0.06,
        "return": 0.08,
        "beneficiary": "Self",
        "description": "Down payment + stamp duty and registration for purchasing a residential apartment.",
    },
]


def epf_projected_balance(
    current_balance: float,
    monthly_basic_da: float,
    annual_salary_growth: float,
    epf_interest_rate: float,
    years: int,
) -> float:
    """Project Employee Provident Fund (EPF) accumulation up to retirement.

    Indian EPF rules:
    - Employee contribution: 12% of Basic + DA.
    - Employer contribution to EPF: 3.67% of Basic + DA (8.33% up to ceiling goes to EPS).
    - Total monthly EPF credit: 15.67% of Basic + DA.
    - Compounded monthly or annually at Government announced interest rate (e.g. 8.25%).
    """
    balance = current_balance
    monthly_rate = epf_interest_rate / 12
    basic = monthly_basic_da

    for yr in range(1, years + 1):
        for _ in range(12):
            monthly_contrib = basic * 0.1567
            balance = balance * (1 + monthly_rate) + monthly_contrib
        basic *= 1 + annual_salary_growth
    return balance


def ppf_projected_balance(
    current_balance: float,
    annual_deposit: float,
    ppf_interest_rate: float,
    years: int,
) -> float:
    """Project Public Provident Fund (PPF) accumulation.

    Rules:
    - Max deposit: ₹1,50,000 per financial year.
    - Compounded annually at Government declared rate (currently 7.1%).
    """
    annual_contrib = min(annual_deposit, 150000.0)
    balance = current_balance
    for _ in range(years):
        balance = (balance + annual_contrib) * (1 + ppf_interest_rate)
    return balance


def nps_projected_corpus(
    current_balance: float,
    monthly_contribution: float,
    annual_growth: float,
    years: int,
) -> dict[str, float]:
    """Project National Pension System (NPS Tier-I) corpus and retirement payout.

    At age 60:
    - Up to 60% can be withdrawn tax-free as a lump sum.
    - Minimum 40% must be used to purchase an annuity (annuity income is taxable).
    """
    months = years * 12
    monthly_r = (1 + annual_growth) ** (1 / 12) - 1 if annual_growth > 0 else 0.0
    balance = current_balance
    for _ in range(months):
        balance = balance * (1 + monthly_r) + monthly_contribution

    lump_sum_tax_free = balance * 0.60
    annuity_corpus = balance * 0.40
    # Assuming typical ~6.5% life annuity rate in India:
    est_monthly_annuity_pension = (annuity_corpus * 0.065) / 12

    return {
        "total_corpus": balance,
        "lump_sum_60_pct_tax_free": lump_sum_tax_free,
        "annuity_corpus_40_pct": annuity_corpus,
        "est_monthly_pension": est_monthly_annuity_pension,
    }


SCHOOL_TYPE_COSTS: dict[str, dict[str, int]] = {
    "Private (South India)": {
        "infant": 15000,
        "pre_primary": 12000,
        "primary": 15000,
        "middle": 22000,
        "board_coaching": 35000,
    },
    "Premium / International": {
        "infant": 22000,
        "pre_primary": 25000,
        "primary": 32000,
        "middle": 42000,
        "board_coaching": 55000,
    },
    "Govt / Aided": {
        "infant": 8000,
        "pre_primary": 3000,
        "primary": 4000,
        "middle": 6000,
        "board_coaching": 15000,
    },
}

COLLEGE_STREAM_MONTHLY_COSTS: dict[str, int] = {
    "Engineering / Tech (Private)": 30000,
    "Medical (Private MBBS)": 95000,
    "NIT / IIT / Govt": 15000,
    "Commerce / Arts": 12000,
    "Abroad UG": 120000,
}


def default_life_phase_config() -> dict[str, Any]:
    """Return default checkbox-driven configuration for dynamic life-phase expenses."""
    return {
        "enable_children": False,
        "num_children": 1,
        "children": [
            {
                "name": "Child 1",
                "age": 3,
                "school_type": "Private (South India)",
                "college_stream": "Engineering / Tech (Private)",
                "edu_inflation_pct": 10.0,
            }
        ],
        "enable_medical": False,
        "med_50_60_monthly": 8000,
        "med_60_70_monthly": 15000,
        "med_70_plus_monthly": 30000,
        "med_inflation_pct": 11.0,
        "enable_parents": False,
        "parents_monthly": 15000,
        "parents_start_age": 42,
        "parents_end_age": 65,
        "parents_inflation_pct": 8.0,
        "enable_loan_transition": False,
        "loan_emi_monthly": 35000,
        "loan_end_age": 48,
        "enable_milestones": False,
        "child_wedding_cost": 2000000,
        "child_wedding_parent_age": 58,
        "abroad_pg_cost": 0,
        "abroad_pg_parent_age": 55,
        "milestone_inflation_pct": 8.0,
        "enable_lifestyle_adjustments": False,
        "post_retire_work_drop_monthly": 10000,
        "early_retire_travel_monthly": 15000,
        "travel_end_age": 65,
        "lifestyle_inflation_pct": 6.0,
    }


def build_life_phases_from_config(
    config: dict[str, Any],
    current_age: int,
    retirement_age: int,
) -> list[Any]:
    """Convert checkbox-driven life-phase configuration into LifePhase objects."""
    from firecalc.calculations import LifePhase

    phases: list[LifePhase] = []

    if config.get("enable_children"):
        children = config.get("children", [])
        num_children = int(config.get("num_children", len(children)))
        for idx in range(min(num_children, len(children))):
            child = children[idx]
            child_name = str(child.get("name") or f"Child {idx + 1}")
            child_age = int(child.get("age", 3))
            school_type = str(child.get("school_type", "Private (South India)"))
            college_stream = str(child.get("college_stream", "Engineering / Tech (Private)"))
            edu_inf = float(child.get("edu_inflation_pct", 10.0)) / 100.0
            school_costs = SCHOOL_TYPE_COSTS.get(school_type, SCHOOL_TYPE_COSTS["Private (South India)"])
            college_monthly = COLLEGE_STREAM_MONTHLY_COSTS.get(college_stream, 30000)

            stages = [
                ("Infant / Daycare (0-2)", 0, 3, school_costs["infant"]),
                ("Pre-Primary (3-5)", 3, 6, school_costs["pre_primary"]),
                ("Primary School (6-10)", 6, 11, school_costs["primary"]),
                ("Middle School (11-15)", 11, 16, school_costs["middle"]),
                ("Board + Coaching (16-18)", 16, 19, school_costs["board_coaching"]),
                (f"College UG ({college_stream})", 19, 23, college_monthly),
            ]
            for stage_label, c_start, c_end, monthly_amt in stages:
                p_start = current_age + (c_start - child_age)
                p_end = current_age + (c_end - child_age)
                if p_end <= current_age or monthly_amt <= 0:
                    continue
                phases.append(
                    LifePhase(
                        name=f"{child_name}: {stage_label}",
                        start_age=max(current_age, p_start),
                        end_age=p_end,
                        monthly_amount=float(monthly_amt),
                        annual_inflation=edu_inf,
                        category_group="Children & Education",
                        enabled=True,
                    )
                )

    if config.get("enable_medical"):
        med_inf = float(config.get("med_inflation_pct", 11.0)) / 100.0
        med_bands = [
            ("Medical Escalation (50-60)", 50, 60, float(config.get("med_50_60_monthly", 8000))),
            ("Medical Escalation (60-70)", 60, 70, float(config.get("med_60_70_monthly", 15000))),
            ("Medical & Elder Care (70+)", 70, 120, float(config.get("med_70_plus_monthly", 30000))),
        ]
        for label, s_age, e_age, amt in med_bands:
            if amt > 0:
                phases.append(
                    LifePhase(
                        name=label,
                        start_age=s_age,
                        end_age=e_age,
                        monthly_amount=amt,
                        annual_inflation=med_inf,
                        category_group="Medical (50+)",
                        enabled=True,
                    )
                )

    if config.get("enable_parents"):
        p_amt = float(config.get("parents_monthly", 15000))
        p_start = int(config.get("parents_start_age", 42))
        p_end = int(config.get("parents_end_age", 65))
        p_inf = float(config.get("parents_inflation_pct", 8.0)) / 100.0
        if p_amt > 0 and p_end > p_start:
            phases.append(
                LifePhase(
                    name="Parents / In-Laws Care",
                    start_age=p_start,
                    end_age=p_end,
                    monthly_amount=p_amt,
                    annual_inflation=p_inf,
                    category_group="Parents Care",
                    enabled=True,
                )
            )

    if config.get("enable_loan_transition"):
        emi = float(config.get("loan_emi_monthly", 35000))
        end_age = int(config.get("loan_end_age", 48))
        if emi > 0:
            phases.append(
                LifePhase(
                    name="Home Loan Paid Off (EMI Freed)",
                    start_age=end_age,
                    end_age=120,
                    monthly_amount=-emi,
                    annual_inflation=0.0,
                    category_group="Loan / EMI Freed",
                    enabled=True,
                )
            )

    if config.get("enable_milestones"):
        m_inf = float(config.get("milestone_inflation_pct", 8.0)) / 100.0
        wedding_cost = float(config.get("child_wedding_cost", 0))
        wedding_age = int(config.get("child_wedding_parent_age", 58))
        if wedding_cost > 0:
            phases.append(
                LifePhase(
                    name="Child Wedding Milestone",
                    start_age=wedding_age,
                    end_age=wedding_age + 1,
                    monthly_amount=wedding_cost / 12.0,
                    annual_inflation=m_inf,
                    category_group="One-Time Milestones",
                    enabled=True,
                )
            )
        pg_cost = float(config.get("abroad_pg_cost", 0))
        pg_age = int(config.get("abroad_pg_parent_age", 55))
        if pg_cost > 0:
            phases.append(
                LifePhase(
                    name="Abroad PG / Higher Studies",
                    start_age=pg_age,
                    end_age=pg_age + 1,
                    monthly_amount=pg_cost / 12.0,
                    annual_inflation=m_inf,
                    category_group="One-Time Milestones",
                    enabled=True,
                )
            )

    if config.get("enable_lifestyle_adjustments"):
        l_inf = float(config.get("lifestyle_inflation_pct", 6.0)) / 100.0
        work_drop = float(config.get("post_retire_work_drop_monthly", 10000))
        travel_boost = float(config.get("early_retire_travel_monthly", 15000))
        travel_end = int(config.get("travel_end_age", 65))
        if work_drop > 0:
            phases.append(
                LifePhase(
                    name="Work-Related Expense Drop",
                    start_age=retirement_age,
                    end_age=120,
                    monthly_amount=-work_drop,
                    annual_inflation=l_inf,
                    category_group="Lifestyle Adjustments",
                    enabled=True,
                )
            )
        if travel_boost > 0 and travel_end > retirement_age:
            phases.append(
                LifePhase(
                    name="Early Retirement Travel",
                    start_age=retirement_age,
                    end_age=travel_end,
                    monthly_amount=travel_boost,
                    annual_inflation=l_inf,
                    category_group="Lifestyle Adjustments",
                    enabled=True,
                )
            )

    return phases

