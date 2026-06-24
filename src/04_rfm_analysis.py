import pandas as pd
raw_df = pd.read_csv('dataset/retail_clean.csv')
df = raw_df.copy()
def R_score(x):
    if x <= 14:
        return 5
    elif x <= 35:
        return 4
    elif x <= 70:
        return 3
    elif x <= 175:
        return 2
    else:
        return 1
def F_score(x):
    if x <= 1:
        return 1
    elif x <= 2:
        return 2
    elif x <= 3:
        return 3
    elif x <= 6:
        return 4
    else:
        return 5
def M_score(x):
    if x <= 252:
        return 1
    elif x <= 506:
        return 2
    elif x <= 992:
        return 3
    elif x <= 2146:
        return 4
    else:
        return 5

# 按照RFM获取数据
df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate']).dt.normalize()
analysis_date = df['InvoiceDate'].max()
last_purchase_time = df.groupby('Customer ID')['InvoiceDate'].max()
order_num = df.groupby('Customer ID')['Invoice'].nunique()
amount = (df.groupby('Customer ID')['amount'].sum()).round(2)
interval_days = analysis_date - last_purchase_time 
interval_days = interval_days.dt.days.astype('Int64')
rfm_df = pd.concat([interval_days, order_num, amount], axis=1, keys=['R', 'F', 'M'])
# print(rfm_df.head())
# print(rfm_df['R'].describe())
# print(rfm_df['F'].describe())
# print(rfm_df['M'].describe())
# print(rfm_df.sort_values('M',ascending=False).head(10))
# print(rfm_df['M'].quantile([0.9,0.95,0.99]))
# print(rfm_df[['R','F','M']].quantile([0.2,0.4,0.6,0.8]))

# 使用自定义策略进行打分
rfm_df['R_score'] =rfm_df['R'].apply(R_score)
rfm_df['F_score'] =rfm_df['F'].apply(F_score)
rfm_df['M_score'] =rfm_df['M'].apply(M_score)
# print(rfm_df['R_score'].value_counts())
# print(rfm_df['F_score'].value_counts())
# print(rfm_df['M_score'].value_counts())

# 用户分层
rfm_df['R_flag'] = (rfm_df['R_score'] >= 4).astype(int)
rfm_df['F_flag'] = (rfm_df['F_score'] >= 4).astype(int)
rfm_df['M_flag'] = (rfm_df['M_score'] >= 4).astype(int)
rfm_df['segment'] = (
    rfm_df['R_flag'].astype(str)
    + rfm_df['F_flag'].astype(str)
    + rfm_df['M_flag'].astype(str)
)
segment_map = {
    '111':'核心价值用户',
    '110':'高频活跃用户',
    '101':'高消费新用户',
    '100':'普通新用户',
    '011':'沉睡高价值用户',
    '010':'沉睡高频用户',
    '001':'沉睡高消费用户',
    '000':'低价值流失用户'
}

rfm_df['segment_name'] = (
    rfm_df['segment'].map(segment_map)
)

rfm_df['segment_name'].value_counts()
segment_cnt = rfm_df['segment_name'].value_counts(normalize=True).mul(100).round(2)
print(segment_cnt)
segment_contribution = rfm_df.groupby('segment_name')['M'].agg(['count','sum','mean']).sort_values('sum',ascending=False)
print(segment_contribution.round(2))

# rfm_df.to_csv('output/rfm_df.csv')




