--  清洗 
CREATE TABLE retail_clean AS
SELECT
    Invoice,
    StockCode,
    Description,
    Quantity,
    InvoiceDate,
    Price,
   `Customer ID`,
     Country,
     Quantity * Price AS amount
  FROM retail_dataset
  WHERE `Customer ID` IS NOT NULL
  AND Quantity > 0
  AND Price > 0
  AND Invoice NOT LIKE 'C%';

--   清洗过后 
SELECT COUNT(*) FROM retail_clean; 
SELECT COUNT(DISTINCT `Customer ID`) FROM retail_clean; 
SELECT COUNT(DISTINCT Invoice) FROM retail_clean; 
SELECT MIN(invoiceDate),MAX(invoiceDate) FROM retail_clean; 
SELECT SUM(amount) FROM retail_clean; 

