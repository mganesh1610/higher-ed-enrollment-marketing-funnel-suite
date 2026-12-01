-- Higher-Education Multi-Channel Enrollment Marketing Funnel Views (Power BI / Looker Studio Ready)

CREATE VIEW IF NOT EXISTS vw_program_modality_benchmark AS
SELECT
    modality,
    COUNT(*) AS total_students,
    SUM(first_choice_flag) AS first_choice_applicants,
    ROUND(100.0 * SUM(first_choice_flag) / COUNT(*), 2) AS first_choice_share_pct,
    SUM(enrolled_persisted) AS persisted_or_graduated,
    ROUND(100.0 * SUM(enrolled_persisted) / COUNT(*), 2) AS persistence_rate_pct,
    SUM(graduated) AS graduated_count,
    ROUND(100.0 * SUM(graduated) / COUNT(*), 2) AS graduation_rate_pct,
    ROUND(AVG(age_at_enrollment), 2) AS avg_age_at_enrollment,
    ROUND(100.0 * SUM(scholarship_holder) / COUNT(*), 2) AS scholarship_share_pct
FROM dim_program_enrollments
GROUP BY modality
ORDER BY total_students DESC;

CREATE VIEW IF NOT EXISTS vw_program_family_demand AS
WITH program_agg AS (
    SELECT
        program_family,
        modality,
        COUNT(*) AS cohort_size,
        SUM(enrolled_persisted) AS retained_count,
        SUM(graduated) AS graduated_count,
        AVG(admission_grade) AS avg_admission_grade
    FROM dim_program_enrollments
    GROUP BY program_family, modality
)
SELECT
    program_family,
    modality,
    cohort_size,
    retained_count,
    ROUND(100.0 * retained_count / cohort_size, 2) AS persistence_rate_pct,
    graduated_count,
    ROUND(100.0 * graduated_count / cohort_size, 2) AS graduation_rate_pct,
    ROUND(avg_admission_grade, 2) AS avg_admission_grade
FROM program_agg
ORDER BY cohort_size DESC;

CREATE VIEW IF NOT EXISTS vw_web_channel_enrollment_funnel AS
WITH channel_base AS (
    SELECT
        channel_group,
        COUNT(*) AS sessions,
        SUM(engaged_lead) AS engaged_leads,
        SUM(info_session_assisted) AS info_assisted_sessions,
        SUM(application_submitted) AS applications,
        AVG(total_duration_sec) AS avg_duration_sec,
        AVG(bounce_rate) AS avg_bounce_rate
    FROM fact_web_landing_sessions
    GROUP BY channel_group
)
SELECT
    channel_group,
    sessions,
    engaged_leads,
    ROUND(100.0 * engaged_leads / sessions, 2) AS visit_to_lead_pct,
    info_assisted_sessions,
    applications,
    ROUND(100.0 * applications / sessions, 2) AS app_cvr_pct,
    ROUND(100.0 * applications / NULLIF(engaged_leads, 0), 2) AS lead_to_app_pct,
    ROUND(avg_duration_sec, 1) AS avg_duration_sec,
    ROUND(100.0 * avg_bounce_rate, 2) AS avg_bounce_rate_pct
FROM channel_base
ORDER BY applications DESC;

CREATE VIEW IF NOT EXISTS vw_multichannel_campaign_arm_funnel AS
SELECT
    acquisition_channel,
    campaign_arm,
    COUNT(*) AS prospects_targeted,
    SUM(inquired_visit) AS inquiries,
    ROUND(100.0 * SUM(inquired_visit) / COUNT(*), 2) AS inquiry_rate_pct,
    SUM(enrolled_conversion) AS enrollments,
    ROUND(100.0 * SUM(enrolled_conversion) / COUNT(*), 2) AS enrollment_rate_pct,
    ROUND(SUM(tuition_value_proxy), 2) AS attributed_value_proxy
FROM fact_multichannel_campaigns
GROUP BY acquisition_channel, campaign_arm
ORDER BY acquisition_channel, enrollment_rate_pct DESC;
