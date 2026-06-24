import pandas as pd
from sqlalchemy import create_engine  # pyright: ignore[reportMissingImports]
engine = create_engine("mysql+pymysql://XXX:XXX@localhost/ecommerceData")
raw_df = pd.read_excel('dataset/online_retail_II.xlsx')
raw_df.to_csv('dataset/online_retail.csv', index=False, encoding='utf-8-sig')
file = 'dataset/online_retail.csv'
for chunk in pd.read_csv(file,chunksize=50000):
    chunk.to_sql('retail_dataset',con=engine, if_exists='append', index=False)
