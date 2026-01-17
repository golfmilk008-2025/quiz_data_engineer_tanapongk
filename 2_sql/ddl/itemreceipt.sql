CREATE TABLE itemreceipt (
  receiptid        TEXT NOT NULL,
  linenumber       INT  NOT NULL,
  expirydate       DATE NOT NULL,
  itemid           TEXT NOT NULL,
  quantity           NUMERIC(18,4) NOT NULL,
  purchasedamount   NUMERIC(18,4) NOT NULL,
  supplierid        TEXT,
  receivedtime      timestamptz,
  currencycode      CHAR(3),
  sourceid          TEXT,
  msgtime           timestamptz,
  msgtype           TEXT,
  ordertype         TEXT,
  PRIMARY KEY (receiptid, linenumber, expirydate)
);
