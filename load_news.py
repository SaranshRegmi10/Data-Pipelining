from sqlalchemy import create_engine
import os
import pandas as pd
from dotenv import load_dotenv

load_dotenv()

def load_to_mysql(df):
    if df is None or df.empty:
        print('No data to load')
        return None
    
    user = os.getenv('DB_User')
    password = os.getenv("DB_Password")
    host = os.getenv("DB_Host")
    database = os.getenv("DB_Database")


    connection_string = f"mysql+pymysql://{user}:{password}@{host}/{database}"
    engine = create_engine(connection_string)

    print(f'Connecting to database to load {len(df)} articles...')

    try:
        df.to_sql('news_articles',con=engine,if_exists = 'append',index=False)
        print("Data Sucessfully loaded to MYSQL")
    except Exception as e:
        print(f"Loading failed:{e}")
