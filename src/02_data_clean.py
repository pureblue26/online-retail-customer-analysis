import pandas as pd
from sqlalchemy import create_engine  # pyright: ignore[reportMissingImports]
engine = create_engine("mysql+pymysql://XXX:XXX@localhost/ecommerceData")


df = pd.read_sql("SELECT * FROM retail_clean", engine)
df.to_csv('dataset/retail_clean.csv', index=False, encoding='utf-8-sig')

