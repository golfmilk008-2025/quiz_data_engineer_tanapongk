CREATE TABLE promotion (
  promotionid    TEXT NOT NULL,
  productsku     TEXT NOT NULL,
  promotionname  TEXT,
  starttime      timestamptz,
  endtime        timestamptz,
  sourceid       TEXT,
  msgtime        timestamptz,
  msgtype        TEXT,
  PRIMARY KEY (promotionid, productsku)
);



