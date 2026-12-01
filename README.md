# Higher-Education Multi-Channel Enrollment Marketing Funnel & Yield Analytics Suite

An end-to-end higher-education enrollment marketing analytics, campaign brief governance, A/B messaging experimentation, and channel budget optimization platform built in **Python, SQL (SQLite Joins & CTEs), GA4/UTM Governance, Excel (`openpyxl`), and Power BI / Looker Studio-ready data marts**.

---

## 1. Architecture & Workflow

```mermaid
flowchart LR
    A["80,754 SHA-256 Verified Public Records\n(Higher-Ed Cohorts + Multi-Channel + Web)"] --> B["SQLite Relational Mart\n(4 Power BI / Looker SQL Views)"]
    B --> C["Online vs. Immersion\nProgram Demand Benchmarks"]
    B --> D["Email & Landing-Page\nA/B Readout (Holm-Bonferroni)"]
    B --> E["Bounded Hill Elasticity\n$480K Budget Reallocation ($0 Drift)"]
    B --> F["GA4 & UTM Tracking\nGovernance Audit (570 Flags)"]
    C & D & E & F --> G["4-Tab Formula Excel Tracker\n+ Program Launch Campaign Brief"]
```

---

## 2. Verified Public Datasets & Provenance

| Dataset | Scale | Direct Source | SHA-256 Checksum |
| :--- | :--- | :--- | :--- |
| UCI Higher Education Student Enrollment & Academic Success (DOI `10.24432/C5MC89`, CC BY 4.0) | `4,424` student records across `17` degree programs (`Immersion` vs. `Online/Flexible`) | `https://archive.ics.uci.edu/static/public/697/predict+students+dropout+and+academic+success.zip` | `e90e55fd65ec462ae283ebeb2cca409319e3460ed898d8754f62fb35cc83a65d` |
| Kevin Hillstrom MineThatData Multi-Channel Campaign Dataset | `64,000` randomized multi-channel journeys × `12` attributes | `http://www.minethatdata.com/Kevin_Hillstrom_MineThatData_E-MailAnalytics_DataMiningChallenge_2008.03.20.csv` | `0e5893329d8b93cefecc571777672028290ab69865718020c78c7284f291aece` |
| UCI Online Shoppers Web & Landing Page Funnel Dataset (DOI `10.24432/C5F88Q`, CC BY 4.0) | `12,330` web sessions × `18` telemetry features | `https://archive.ics.uci.edu/static/public/468/online+shoppers+purchasing+intention+dataset.zip` | `2972e6184d3ad7beaaa831d9fc2b059dc3ee29df69d1ec593c466a5cd8485d14` |

- **Backup Public Datasets:** NCES IPEDS Complete Data Files (`https://nces.ed.gov/ipeds/datacenter/data`) and U.S. Dept. of Education College Scorecard (`https://collegescorecard.ed.gov/data`).

---

## 3. Verified Execution Highlights

| Metric | Verified Output |
| :--- | :---: |
| Combined SHA-256 Verified Records | `80,754` (`80K+` rounded) |
| Info-Session / Program Content Landing Page Conversion vs. Direct-Only | `23.30%` vs. `13.35%` (`+74.50%` rel. lift / `1.7x`, `Z = 12.51`, Holm `p < 1e-12`) |
| Email Nurture vs. Holdout Inquiry Rate | `16.70%` vs. `10.62%` (`+57.35%` rel. lift, `Z = 20.51`, Holm `p < 1e-12`) |
| Email Nurture vs. Holdout Enrollment Conversion | `1.07%` vs. `0.57%` (`+86.53%` rel. lift, `Z = 6.24`, Holm `p = 8.54e-10`) |
| Career-Outcome Email Messaging vs. Holdout Enrollment | `1.25%` vs. `0.57%` (`+118.84%` rel. lift, `Z = 7.39`, Holm `p = 4.57e-13`) |
| Immersion vs. Online/Flexible Cohort Age & First-Choice Intent | Immersion: `22.0 yrs` / `65.47%` 1st-choice (`69.20%` persistence); Flexible: `33.3 yrs` / `92.34%` 1st-choice |
| Bounded `$480,000.00` Channel Budget Reallocation | `+47.46` projected incremental applications (`+2.49%`), `$0.00` budget conservation drift |
| GA4 / UTM Tracking Governance Anomalies Flagged | `570` categorized telemetry issues with remediation playbooks |
| Automated Unit & Data Integrity Tests | `5/5 Passed` (`SQLite PRAGMA integrity_check = ok`) |

---

## 4. Quick Start

```bash
python3 src/enrollment_funnel_engine.py
python3 src/export_campaign_brief_and_tracker.py
python3 -m unittest discover -s tests -v
```

---

## 5. Repository Structure

```text
higher-ed-enrollment-marketing-funnel-suite/
├── README.md
├── docs/
│   └── schema_and_methodology.md
├── outputs/
│   ├── ab_messaging_and_landing_page_readout.csv
│   ├── channel_funnel_and_budget_optimization.csv
│   ├── enrollment_funnel_validation_summary.json
│   ├── enrollment_marketing_funnel_tracker.xlsx
│   ├── ga4_utm_tracking_governance_audit.csv
│   ├── program_family_demand_mart.csv
│   ├── program_launch_campaign_brief.md
│   └── program_modality_benchmark.csv
├── sql/
│   └── enrollment_funnel_views.sql
├── src/
│   ├── enrollment_funnel_engine.py
│   └── export_campaign_brief_and_tracker.py
└── tests/
    └── test_enrollment_funnel.py
```
