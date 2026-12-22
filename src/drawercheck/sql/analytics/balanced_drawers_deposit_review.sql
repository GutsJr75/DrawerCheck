-- Find bank review leads where every drawer was within tolerance.
-- Include incomplete deposit calculations so gaps in coverage remain visible.
WITH drawer_counts AS (
    SELECT
        business_date,
        COUNT(*) AS drawer_count,
        COUNT(*) FILTER (WHERE status = 'balanced') AS balanced_drawer_count
    FROM shift_outcomes
    GROUP BY business_date
)
SELECT
    day.business_date,
    drawers.drawer_count,
    drawers.balanced_drawer_count,
    CASE
        WHEN day.expected_deposit_cents IS NULL THEN 'expected_deposit_unknown'
        ELSE lead.issue
    END AS finding,
    day.expected_deposit_cents,
    lead.deposit_date,
    lead.actual_deposit_cents,
    lead.difference_cents
FROM deposit_days AS day
JOIN drawer_counts AS drawers ON drawers.business_date = day.business_date
LEFT JOIN deposit_review_leads AS lead ON lead.business_date = day.business_date
WHERE day.expected_deposit_cents IS NULL
    OR (
        drawers.drawer_count = drawers.balanced_drawer_count
        AND lead.business_date IS NOT NULL
    )
ORDER BY day.business_date;
