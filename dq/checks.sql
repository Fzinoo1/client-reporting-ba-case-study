-- Data-quality checks run before each quarterly client report batch.
-- Each check returns the rows that FAIL. An empty result means the check passed.
-- :period_end is the reporting period end date (YYYY-MM-DD).
-- Header format read by run_checks.py:
--   -- check: <ID> | <severity> | <requirement IDs> | <description>

-- check: DQ-01 | blocking | FR-03 | Holding priced more than 3 days before period end
SELECT h.portfolio_id, h.instrument_id, MAX(p.price_date) AS last_price_date
FROM holdings h
JOIN prices p ON p.instrument_id = h.instrument_id
WHERE p.price_date <= :period_end
GROUP BY h.portfolio_id, h.instrument_id
HAVING julianday(:period_end) - julianday(MAX(p.price_date)) > 3;

-- check: DQ-02 | blocking | FR-03 | Holding has no price at all
SELECT h.portfolio_id, h.instrument_id
FROM holdings h
LEFT JOIN prices p ON p.instrument_id = h.instrument_id AND p.price_date <= :period_end
WHERE p.instrument_id IS NULL;

-- check: DQ-03 | blocking | FR-07 | Client wants the responsible investment section but a holding has no RI rating
SELECT c.client_id, h.portfolio_id, h.instrument_id
FROM clients c
JOIN portfolios po ON po.client_id = c.client_id
JOIN holdings h ON h.portfolio_id = po.portfolio_id
JOIN instruments i ON i.instrument_id = h.instrument_id
WHERE c.ri_preference = 'Y' AND (i.ri_rating IS NULL OR i.ri_rating = '');

-- check: DQ-04 | blocking | FR-04 | Negative holding quantity
SELECT portfolio_id, instrument_id, quantity
FROM holdings
WHERE CAST(quantity AS REAL) < 0;

-- check: DQ-05 | warning | FR-09 | Portal client has no email address for the "report ready" notice
-- Returns the client ID only. Operations can look the client up; the exceptions list does not need the name (data minimisation, NFR-02).
SELECT client_id
FROM clients
WHERE report_channel = 'portal' AND (email IS NULL OR email = '');
