-- Count qualifying shortages over the current and preceding shifts per cashier.
-- Keep open and incomplete shifts in the window so older shortages expire.
-- Bind the number of preceding shifts first and the minimum shortage count second.
WITH rolling AS (
    SELECT
        shift_code,
        cashier_id,
        business_date,
        opened_at,
        COUNT(*) OVER shift_window AS shifts_in_window,
        SUM(is_qualifying_shortage) OVER shift_window AS shortages_in_window
    FROM shift_shortage_inputs
    WINDOW shift_window AS (
        PARTITION BY cashier_id
        ORDER BY business_date, opened_at, shift_code
        ROWS BETWEEN ? PRECEDING AND CURRENT ROW
    )
)
SELECT
    business_date,
    shift_code,
    cashier_id,
    shifts_in_window,
    shortages_in_window
FROM rolling
WHERE shortages_in_window >= ?
ORDER BY business_date, opened_at, shift_code;
