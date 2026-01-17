## Exercise:
  We provide you some sample JSON data files from Operational Systems in the "data" directory for you to see the data schema. Based on the sample data schema, please design tables in a relational database and implement data pipeline.

  1. Please design and provide (1) a simple ER Diagram picture and (2) DDL for each table required for storing the data in a relational database. (We want to see your understanding about designing data model)
  
  2. Using the tables you designed, please write a SQL query to show monthly sales amount in USD for each promotion. Assuming that we have millions of SalesOrder records in our SQL data platform. (We want to see how you code in SQL. The correctness and query performance will be considered)
  
  3. (Plus: Optional) Using the tables you designed, please write a SQL to calculate Cost of Goods Sold for each Sales Order by assuming that we always sell the items in the same order as the receiving (First-In-First-Out) and the purchased amount is the only cost for the sales. Assuming that we have millions of SalesOrder and ItemReceipt records in our SQL data platform. (We want to see how you code in SQL. The correctness and query performance will be considered)

## Remark: 
  1. The provided data is only a few sample records just for you to have idea on how the data looks like. Your design and implementation need to support millions of records.
  
  2. Any unclear requirements, you can design your way that makes sense to handle your concerns and please explain what are the issues and how do you solve each of them. You're also welcome to ask us as well.
  
  3. SQL for PostgreSQL is recommended. (Other database is also fine but please specify)