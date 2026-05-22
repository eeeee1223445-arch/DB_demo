import pandas as pd
import sqlite3
import json

with open('companies.json', encoding='utf-8') as f:
    data = json.load(f)
df = pd.json_normalize(data['companies'])

conn = sqlite3.connect('DB')
df.to_sql('Companies', conn, if_exists='append', index=False)
conn.close()

