# Schema, Statistical Formulations & Governance Documentation

## 1. Relational Mart Schema (`outputs/enrollment_funnel_mart.db`)

### `dim_program_enrollments` (`4,424` rows)
- Source: UCI Predict Students' Dropout and Academic Success (DOI `10.24432/C5MC89`)
- Columns: `student_id` (PK), `course_id`, `program_family` (17 mapped degree families), `modality` (`Immersion_Daytime` vs. `Online_Flexible_Evening`), `application_mode`, `application_order`, `first_choice_flag`, `scholarship_holder`, `age_at_enrollment`, `admission_grade`, `enrolled_persisted`, `graduated`, `outcome`.

### `fact_multichannel_campaigns` (`64,000` rows)
- Source: Kevin Hillstrom MineThatData Multi-Channel Marketing Dataset
- Columns: `prospect_id` (PK), `acquisition_channel` (`Paid_Search_and_Web`, `Paid_Social_and_Mobile`, `Integrated_MultiChannel`), `campaign_arm` (`Control_No_Email`, `Career_Outcome_Messaging`, `Flexible_Modality_Messaging`), `new_prospect`, `recency_months`, `prior_engagement_score`, `inquired_visit`, `enrolled_conversion`, `tuition_value_proxy`.

### `fact_web_landing_sessions` (`12,330` rows)
- Source: UCI Online Shoppers Purchasing Intention Dataset (DOI `10.24432/C5F88Q`)
- Columns: `session_id` (PK), `month`, `channel_group` (`Paid_Search`, `Email_Nurture`, `Paid_Social`, `Organic_Web_Referral`), `visitor_type`, `info_pages`, `program_pages`, `admin_pages`, `total_duration_sec`, `bounce_rate`, `exit_rate`, `engaged_lead`, `info_session_assisted`, `application_submitted`.

## 2. Statistical Formulations

### Two-Proportion Z-Test with Holm-Bonferroni Multiplicity Control
For treatment arm $(x_1, n_1)$ and control arm $(x_2, n_2)$ with pooled rate $\hat{p} = (x_1 + x_2)/(n_1 + n_2)$:
$$Z = \frac{\hat{p}_1 - \hat{p}_2}{\sqrt{\hat{p}(1-\hat{p})\left(\frac{1}{n_1} + \frac{1}{n_2}\right)}}$$
Adjusted across $m = 5$ simultaneous recruitment tests via Holm-Bonferroni step-down scaling $p_{\text{adj},(k)} = \min(1, (m - k + 1) \cdot p_{(k)})$.

### Bounded Diminishing-Returns Hill Budget Reallocation
Given channel conversion response $C_i(B_i) = \alpha_i B_i^\gamma$ ($\gamma = 0.72$), solve:
$$\max_{B_1, \dots, B_K} \sum_{i=1}^K \alpha_i B_i^\gamma \quad \text{s.t.} \quad \sum_{i=1}^K B_i = B_{\text{total}} = \$480,000.00, \quad 0.65 B_{i,0} \le B_i \le 1.45 B_{i,0}$$
using exact `Decimal` reconciliation (`$0.00` budget conservation drift).
