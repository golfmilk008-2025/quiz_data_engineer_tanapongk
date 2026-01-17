WITH latest_rate AS (
	  SELECT r.currencycode, r.ratedate, r.perusdrate
	FROM acommerce.dailyusdexchangerate r
	JOIN (
	  SELECT currencycode, MAX(ratedate) AS ratedate
	  FROM acommerce.dailyusdexchangerate
	  GROUP BY currencycode
	) m
	  ON m.currencycode = r.currencycode
	 AND m.ratedate     = r.ratedate
)
SELECT
  COALESCE(m.promotionname, 'NO_PROMOTION') AS promotionname,
  date_trunc('month', s.createdtime)::date  AS sale_month,
  SUM(s.grossamount * COALESCE(r.perusdrate, 0)) AS sales_usd
FROM acommerce.salesorder s
LEFT JOIN acommerce.promotion m
  ON s.productid = m.productsku
 AND s.createdtime::date BETWEEN m.starttime::date AND m.endtime::date
LEFT JOIN latest_rate r
  ON r.currencycode = s.currencycode AND r.ratedate::date = s.createdtime::date
WHERE s.grossamount >= 0
GROUP BY promotionname, sale_month
ORDER BY sale_month, promotionname	;
