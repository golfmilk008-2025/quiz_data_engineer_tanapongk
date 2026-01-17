CREATE TABLE shop (
  shopid       TEXT PRIMARY KEY,
  shopname     TEXT,
  country       TEXT,
  createdtime  timestamptz,
  sourceid     TEXT,
  msgtime      timestamptz,
  msgtype      TEXT
);
