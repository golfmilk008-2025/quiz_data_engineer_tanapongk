CREATE TABLE dailyusdexchangerate (
  ratedate      DATE NOT NULL,
  currencycode  CHAR(3) NOT NULL,
  per_usd_rate   NUMERIC(18,6) NOT NULL,  -- เช่น THB ต่อ 1 USD
  sourceid      TEXT,
  msgtime       timestamptz,
  msgtype       TEXT,
  PRIMARY KEY (ratedate, currencycode)
);
