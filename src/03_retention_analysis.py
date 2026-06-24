import pandas as pd
# 读取数据
raw_df = pd.read_csv('dataset/retail_clean.csv')
df = raw_df.copy()
# 格式化日期
df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate']).dt.normalize() 
# 统计各个客户下单分布
user_order = (df.groupby('Customer ID')['Invoice'].nunique().reset_index(name='order_cnt'))
user_order['order_cnt'].value_counts().sort_index()
user_order['order_cnt'].value_counts(normalize=True).mul(100).round(2).sort_index()
(user_order['order_cnt'] > 1).mean()
# user_order.to_csv('output/user_order.csv')



# 统计回购周期
purchase_df = (df[['Customer ID','InvoiceDate']].drop_duplicates().sort_values(['Customer ID','InvoiceDate']))
purchase_df['purchase_rank'] = (purchase_df.groupby('Customer ID').cumcount() + 1)
first_purchase = purchase_df[purchase_df['purchase_rank'] == 1][['Customer ID','InvoiceDate']]
second_purchase = purchase_df[purchase_df['purchase_rank'] == 2][['Customer ID','InvoiceDate']]
# print(len(first_purchase))
# print(len(second_purchase))
repeat_df = first_purchase.merge(second_purchase,on='Customer ID',suffixes=('_first','_second'))
repeat_df['repeat_days'] = (repeat_df['InvoiceDate_second']- repeat_df['InvoiceDate_first']).dt.days
# repeat_df.to_csv('output/repeat.csv')
# print(repeat_df['repeat_days'])
# print(repeat_df['repeat_days'].describe())

# 分箱统计
bins = [0,7,30,90,180,365]
labels = ['0-7天','8-30天','31-90天','91-180天','180天以上']
repeat_df['cycle_group'] = pd.cut(repeat_df['repeat_days'],bins=bins,labels=labels)
result = repeat_df['cycle_group'].value_counts(normalize=True).sort_index().mul(100).round(2)
# print(repeat_df['cycle_group'].value_counts())


# 分析留存率
Cohort_df = (df[['Customer ID','InvoiceDate']].copy())
Cohort_df['order_month'] = (Cohort_df['InvoiceDate'].dt.to_period('M'))
Cohort_df = (Cohort_df[['Customer ID','order_month']].drop_duplicates())
Cohort_df['first_month'] = (Cohort_df.groupby('Customer ID')['order_month'].transform('min'))
Cohort_df['cohort_index'] = (Cohort_df['order_month'] - Cohort_df['first_month']).apply(lambda x: x.n)
cohort_counts = Cohort_df.pivot_table(index='first_month',columns='cohort_index',values='Customer ID',aggfunc='nunique')
# print(cohort_counts.shape)
# print(cohort_counts)
cohort_retention = (cohort_counts.divide(cohort_counts[0],axis=0))
cohort_retention = cohort_retention.fillna(0)
cohort_retention = (cohort_retention*100).round(2).astype(str) + '%'
print(cohort_retention)
# cohort_retention.to_csv('output/cohort_retention.csv')
# print(cohort_retention.round(4))
# print(cohort_retention[[1,2,3]].mean())









