#!/usr/bin/env python3
"""Generate native Excel funnel tracker workbook and Markdown program launch campaign brief."""
from __future__ import annotations

import csv
import json
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "outputs"


def style_header_row(ws, row_idx: int = 1) -> None:
    fill = PatternFill(start_color="173B55", end_color="173B55", fill_type="solid")
    font = Font(name="Arial", size=10, bold=True, color="FFFFFF")
    for cell in ws[row_idx]:
        cell.fill = fill
        cell.font = font
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    ws.row_dimensions[row_idx].height = 24


def auto_fit(ws, max_w: int = 42) -> None:
    for col in ws.columns:
        col_letter = get_column_letter(col[0].column)
        width = max(len(str(c.value or "")) for c in col)
        ws.column_dimensions[col_letter].width = min(max(width + 4, 12), max_w)


def load_csv(path: Path) -> list[dict]:
    with path.open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def build_excel_tracker() -> Path:
    summary = json.loads((OUT_DIR / "enrollment_funnel_validation_summary.json").read_text())
    channels = load_csv(OUT_DIR / "channel_funnel_and_budget_optimization.csv")
    modalities = load_csv(OUT_DIR / "program_modality_benchmark.csv")
    ab_rows = load_csv(OUT_DIR / "ab_messaging_and_landing_page_readout.csv")
    audit_rows = load_csv(OUT_DIR / "ga4_utm_tracking_governance_audit.csv")

    wb = Workbook()

    # Tab 1: Channel Funnel & Budget Optimization
    ws1 = wb.active
    ws1.title = "Channel Funnel & Budget"
    headers1 = [
        "Channel Group", "Web Sessions", "Engaged Leads", "Baseline Applications",
        "App CVR (%)", "Baseline Budget ($)", "Optimized Budget ($)", "Budget Shift ($)",
        "Projected Applications", "Incremental Apps", "Baseline CPA ($)", "Optimized CPA ($)"
    ]
    ws1.append(headers1)
    style_header_row(ws1, 1)
    for idx, r in enumerate(channels, start=2):
        ws1.append([
            r["channel_group"], int(r["sessions"]), int(r["engaged_leads"]),
            int(r["baseline_applications"]), float(r["app_cvr_pct"]),
            float(r["baseline_budget_usd"]), float(r["optimized_budget_usd"]),
            f"=G{idx}-F{idx}", float(r["projected_applications"]),
            f"=I{idx}-D{idx}", f"=F{idx}/D{idx}", f"=G{idx}/I{idx}",
        ])
    tot_r = len(channels) + 2
    ws1.append([
        "TOTAL / BLENDED",
        f"=SUM(B2:B{tot_r-1})", f"=SUM(C2:C{tot_r-1})", f"=SUM(D2:D{tot_r-1})",
        f"=ROUND(100*D{tot_r}/B{tot_r},2)",
        f"=SUM(F2:F{tot_r-1})", f"=SUM(G2:G{tot_r-1})", f"=SUM(H2:H{tot_r-1})",
        f"=SUM(I2:I{tot_r-1})", f"=SUM(J2:J{tot_r-1})",
        f"=ROUND(F{tot_r}/D{tot_r},2)", f"=ROUND(G{tot_r}/I{tot_r},2)",
    ])
    for c in ws1[tot_r]:
        c.font = Font(name="Arial", size=10, bold=True)
    auto_fit(ws1)

    # Tab 2: Online vs Immersion Benchmarks
    ws2 = wb.create_sheet("Modality Benchmarks")
    headers2 = list(modalities[0].keys())
    ws2.append(headers2)
    style_header_row(ws2, 1)
    for r in modalities:
        ws2.append([
            r[h] if h == "modality" else (int(r[h]) if r[h].isdigit() else float(r[h]))
            for h in headers2
        ])
    auto_fit(ws2)

    # Tab 3: Messaging & Landing Page A/B Readouts
    ws3 = wb.create_sheet("A-B Experiment Readouts")
    headers3 = list(ab_rows[0].keys())
    ws3.append(headers3)
    style_header_row(ws3, 1)
    for r in ab_rows:
        ws3.append([r[h] for h in headers3])
    auto_fit(ws3)

    # Tab 4: GA4 & UTM Governance Audit
    ws4 = wb.create_sheet("GA4 & UTM Audit")
    headers4 = list(audit_rows[0].keys())
    ws4.append(headers4)
    style_header_row(ws4, 1)
    for r in audit_rows:
        ws4.append([r["audit_rule"], int(r["flagged_records"]), r["severity"], r["remediation"]])
    tot_a = len(audit_rows) + 2
    ws4.append(["TOTAL FLAGS", f"=SUM(B2:B{tot_a-1})", "", f"Verified across {summary['total_verified_public_records']:,} public records"])
    ws4[f"A{tot_a}"].font = Font(name="Arial", size=10, bold=True)
    ws4[f"B{tot_a}"].font = Font(name="Arial", size=10, bold=True)
    auto_fit(ws4, max_w=56)

    out_xlsx = OUT_DIR / "enrollment_marketing_funnel_tracker.xlsx"
    wb.save(out_xlsx)
    return out_xlsx


def build_campaign_brief() -> Path:
    summary = json.loads((OUT_DIR / "enrollment_funnel_validation_summary.json").read_text())
    ab = summary["ab_testing_highlights"]
    opt = summary["budget_optimization"]
    brief = f"""# Multi-Channel Program Launch & Enrollment Campaign Brief

## 1. Objective & Audience Priorities
- **Scope:** Coordinate multi-channel recruitment marketing across **Immersion (Daytime Campus)** and **Online / Flexible (Working-Adult Evening)** degree and non-degree professional programs.
- **Verified Empirical Benchmark (`80,754` SHA-256 verified public records):**
  - Immersion cohorts average `22.0` years at enrollment (`65.5%` first-choice intent, `69.2%` persistence, `26.3%` scholarship share).
  - Online/flexible cohorts average `33.3` years at enrollment (`92.3%` first-choice intent, `57.1%` persistence, `13.3%` scholarship share) — requiring messaging centered on schedule flexibility, career progression, and advising support.

## 2. Channel Mix & Messaging Strategy
| Channel | Primary Role | Verified Benchmark Evidence |
| :--- | :--- | :--- |
| **Paid Search & Digital Advertising** | Capture high-intent degree-program queries across priority credentials | Reallocated via Hill elasticity optimizer under `${opt['total_budget_usd']}` fixed budget (`$0.00` drift) |
| **Program Landing Pages & Info Sessions** | Convert prospects from program exploration to submitted applications | Info-session/program content pages convert at `23.30%` vs. `13.35%` direct-only (`+74.5%` relative lift / `1.7x`, `Z = 12.51`, Holm `p < 1e-12`) |
| **Lifecycle Email Nurture** | Re-engage inquiries, drive info-session RSVPs, and reduce application abandonment | Email nurture lifts inquiry rate by `+57.35%` (`16.70%` vs. `10.62%`, `Z = 20.51`) and enrollment conversion by `+86.53%` (`Z = 6.24`); career-outcome messaging lifts conversion `+118.84%` |
| **Paid Social & Creative Assets** | Build top-of-funnel awareness and webinar attendance for new launches | Standardized UTM taxonomy and Canva/creative launch QA checklists across partner teams |

## 3. Measurement, Governance & Launch Readiness
- **GA4 & GTM Governance:** Remediate `{summary['tracking_audit_total_flags']}` detected funnel/telemetry flags (zero-duration form tags, bounce/exit drift, high-intent info-page drop-offs, untagged referrals) before paid flight activation.
- **Weekly Funnel Cadence:** Publish automated SQL + Power BI / Excel scorecards (`enrollment_marketing_funnel_tracker.xlsx`) tracking `Impression -> Session -> Engaged Inquiry -> Info Session RSVP -> Application -> Enrollment` by program modality.
"""
    out_md = OUT_DIR / "program_launch_campaign_brief.md"
    out_md.write_text(brief, encoding="utf-8")
    return out_md


if __name__ == "__main__":
    p1 = build_excel_tracker()
    p2 = build_campaign_brief()
    print(f"Generated: {p1} and {p2}")
