CREATE TABLE salesorder (
  salesorderid        TEXT NOT NULL,
  linenumber           INT  NOT NULL,
  itemid               TEXT NOT NULL,
  shopid               TEXT NOT NULL,
  productid            TEXT NOT NULL,        
  createdtime          timestamptz NOT NULL,
  currencycode         CHAR(3) NOT NULL,
  productquantity      NUMERIC(18,4),
  grossamount          NUMERIC(18,4),
  referencelinenumber INT,
  itemtype             TEXT,
  itemquantity         NUMERIC(18,4),
  sourceid             TEXT,
  msgtime              timestamptz,
  msgtype              TEXT,
  ordertype            TEXT,

  PRIMARY KEY (salesorderid, linenumber, itemid)
);
