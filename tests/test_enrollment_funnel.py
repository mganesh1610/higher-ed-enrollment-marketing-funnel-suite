#!/usr/bin/env python3
"""Automated verification suite for Higher-Ed Enrollment Marketing Funnel Suite."""
import json
import sqlite3
import unittest
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs"


class TestEnrollmentFunnelSuite(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.summary = json.loads((OUT / "enrollment_funnel_validation_summary.json").read_text())

    def test_verified_record_totals(self):
        self.assertEqual(self.summary["total_verified_public_records"], 80754)
        self.assertEqual(self.summary["dataset_counts"]["uci_higher_ed_students"], 4424)
        self.assertEqual(self.summary["dataset_counts"]["hillstrom_multichannel_campaigns"], 64000)
        self.assertEqual(self.summary["dataset_counts"]["uci_web_landing_sessions"], 12330)

    def test_sqlite_integrity_and_views(self):
        self.assertEqual(self.summary["sql_integrity_check"], "ok")
        conn = sqlite3.connect(OUT / "enrollment_funnel_mart.db")
        views = [
            "vw_program_modality_benchmark",
            "vw_program_family_demand",
            "vw_web_channel_enrollment_funnel",
            "vw_multichannel_campaign_arm_funnel",
        ]
        for v in views:
            cnt = conn.execute(f"SELECT COUNT(*) FROM {v}").fetchone()[0]
            self.assertGreater(cnt, 0, f"View {v} returned 0 rows")
        conn.close()

    def test_budget_conservation_zero_drift(self):
        opt = self.summary["budget_optimization"]
        self.assertEqual(Decimal(opt["budget_conservation_drift_usd"]), Decimal("0.00"))
        self.assertEqual(Decimal(opt["total_budget_usd"]), Decimal("480000.00"))
        self.assertGreater(opt["projected_applications"], opt["baseline_applications"])

    def test_ab_experiment_statistical_significance(self):
        ab = self.summary["ab_testing_highlights"]
        email_inq = ab["Email_Nurture_vs_Holdout_Inquiry_Rate"]
        self.assertTrue(email_inq["significant_alpha_05"])
        self.assertGreater(email_inq["rel_lift_pct"], 55.0)
        info_lp = ab["Info_Session_Content_Landing_Page_App_Rate"]
        self.assertTrue(info_lp["significant_alpha_05"])
        self.assertGreater(info_lp["rel_lift_pct"], 70.0)

    def test_deliverable_artifacts_exist(self):
        self.assertTrue((OUT / "enrollment_marketing_funnel_tracker.xlsx").is_file())
        self.assertTrue((OUT / "program_launch_campaign_brief.md").is_file())
        self.assertTrue((OUT / "ga4_utm_tracking_governance_audit.csv").is_file())


if __name__ == "__main__":
    unittest.main(verbosity=2)
