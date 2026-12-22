-- One input row per imported shift. SQLite %w starts at Sunday; Monday becomes 0.
-- Python supplies exact cents and the shortage status from the saved policy.
WITH weekday_shifts AS (
    SELECT
        register_id,
        (CAST(strftime('%w', business_date) AS INTEGER) + 6) % 7 AS weekday_index,
        has_known_variance,
        shortage_cents,
        CASE WHEN has_known_variance = 1 AND cash_sales_cents <> '0'
             THEN cash_sales_cents
        END AS eligible_cash_sales_cents
    FROM weekday_shift_inputs
)
SELECT
    register_id,
    weekday_index,
    COUNT(*) AS scheduled_closings,
    COUNT(*) FILTER (WHERE has_known_variance = 1) AS known_variance_closings,
    COUNT(shortage_cents) AS short_closings,
    COUNT(eligible_cash_sales_cents) AS positive_sales_closings,
    sum_cents(eligible_cash_sales_cents)
        FILTER (WHERE eligible_cash_sales_cents IS NOT NULL) AS eligible_cash_sales_cents,
    sum_cents(COALESCE(shortage_cents, '0'))
        FILTER (WHERE eligible_cash_sales_cents IS NOT NULL) AS eligible_shortage_cents
FROM weekday_shifts
GROUP BY register_id, weekday_index
ORDER BY register_id, weekday_index;
