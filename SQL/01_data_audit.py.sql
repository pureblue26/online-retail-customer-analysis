-- # 总记录数 
SELECT COUNT(*) FROM retail_dataset; 
-- # 时间范围 
SELECT MIN(invoiceDate),MAX(invoiceDate) FROM retail_dataset; 
-- # 总订单数 
SELECT COUNT(DISTINCT invoice) FROM retail_dataset; 
-- # 总用户数 
SELECT COUNT(DISTINCT `Customer ID`) FROM retail_dataset; 
-- # 缺失值  
SELECT COUNT(*)  FROM retail_dataset WHERE `Customer ID` IS NULL; 
-- # 退款订单 
SELECT COUNT(DISTINCT Invoice) FROM retail_dataset WHERE Invoice LIKE 'C%'; 
-- # 退款金额 
SELECT SUM(Quantity * Price) FROM retail_dataset WHERE Invoice LIKE 'C%'; 