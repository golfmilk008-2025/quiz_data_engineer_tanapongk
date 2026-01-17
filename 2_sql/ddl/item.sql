CREATE TABLE item (
  itemid       TEXT PRIMARY KEY,
  itemtype     TEXT,
  itemname     TEXT,
  createdtime  timestamptz,
  sourceid     TEXT,
  msgtime      timestamptz,
  msgtype      TEXT
);
