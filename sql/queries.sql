-- queries.sql - the calculations, one per "-- name:" block. Values with a colon are parameters.
-- Tables have the CSV file names. The five price blocks (storage, admin_fee, release, demurrage,
-- local_charges) are run by checks/run_checks.py against real billed amounts.
-- If days_priced is lower than days_asked, some days have no rate on file: say so, do not fill the gap.

-- name: storage
-- :terminal :size :days (paid days per container) :containers
SELECT ROUND(SUM(rate_mxn_per_day * d) * :containers, 2) AS amount, SUM(d) AS days_priced, :days AS days_asked,
       GROUP_CONCAT(d || ' x ' || rate_mxn_per_day || ' (' || status || ')', ' + ') AS breakdown
FROM (SELECT *, MIN(COALESCE(paid_day_to, 99999), :days) - paid_day_from + 1 AS d
      FROM storage_rates WHERE terminal = :terminal AND size_ft = :size AND paid_day_from <= :days ORDER BY paid_day_from);

-- name: admin_fee
-- :terminal :containers. Use only when paid storage days > 0. Empty result = no such fee seen there.
SELECT ROUND(SUM(rate_mxn) * :containers, 2) AS amount, GROUP_CONCAT(name_on_invoice, '; ') AS breakdown
FROM standard_charges WHERE terminal = :terminal AND applies = 'IF_STORAGE' AND basis = 'CONTAINER';

-- name: release
-- :terminal :size :containers. Per-container charges only; charges by weight are in release_by_weight.
SELECT ROUND(SUM(rate_mxn) * :containers, 2) AS amount, GROUP_CONCAT(charge || ' ' || rate_mxn || ' (' || status || ')', ' + ') AS breakdown
FROM standard_charges WHERE terminal = :terminal AND applies = 'ALWAYS' AND basis = 'CONTAINER' AND size_ft IN ('ANY', CAST(:size AS TEXT));

-- name: release_by_weight
-- :terminal :tonnes (total cargo weight; charged in whole tonnes, rounded up)
SELECT charge, rate_mxn, ROUND(rate_mxn * (CAST(:tonnes AS INTEGER) + (:tonnes > CAST(:tonnes AS INTEGER))), 2) AS amount FROM standard_charges
WHERE terminal = :terminal AND applies = 'ALWAYS' AND basis = 'TON';

-- name: demurrage
-- :line :equipment :size :move :free_days :days (days after the last free day) :containers
SELECT ROUND(SUM(usd_per_day * d) * :containers, 2) AS amount, SUM(d) AS days_priced, :days AS days_asked,
       GROUP_CONCAT(d || ' x ' || usd_per_day || ' (' || confidence || ')', ' + ') AS breakdown
FROM (SELECT *, MIN(COALESCE(day_to, 99999), :free_days + :days) - MAX(day_from, :free_days + 1) + 1 AS d
      FROM demurrage_tariffs
      WHERE line = :line AND '|' || equipment || '|' LIKE '%|' || :equipment || '|%' AND '|' || sizes_ft || '|' LIKE '%|' || :size || '|%'
        AND (move IN (:move, 'ALL') OR :move LIKE move || '~_%' ESCAPE '~') ORDER BY day_from)
WHERE d > 0;

-- name: local_charges
-- :line :equipment :containers. One BL. Add IF_, SOMETIMES and OPTIONAL rows by hand.
SELECT ROUND(SUM(amt), 2) AS amount, GROUP_CONCAT(charge || ' ' || amt || ' IVA ' || iva_pct, ' + ') AS breakdown
FROM (SELECT *, usd * CASE basis WHEN 'CONTAINER' THEN :containers ELSE 1 END AS amt FROM local_charges
      WHERE line = :line AND applies = 'ALWAYS' AND (equipment = 'ANY' OR (equipment = 'NOT_REEFER' AND :equipment <> 'REEFER')
            OR '|' || equipment || '|' LIKE '%|' || :equipment || '|%'));

-- name: find_tariff
-- :terminal (tariff file name, e.g. APM) :word. For charges that are not in terminal-costs/data/.
SELECT id, use, service, size_ft, cargo, unit, min_units, rate_mxn, conditions FROM tariffs
WHERE terminal = :terminal AND service LIKE '%' || :word || '%';
