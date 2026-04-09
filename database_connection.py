import pandas as pd
from sqlalchemy import create_engine,text
from dotenv import load_dotenv
import os

load_dotenv()

user = os.getenv('DB_User')
password = os.getenv("DB_Password")
host = os.getenv("DB_Host")
database = os.getenv("DB_Database")


connection_string = f"mysql+pymysql://{user}:{password}@{host}/{database}"
engine = create_engine(connection_string)

try:
    with engine.connect() as connection:
        result = connection.execute(text("select 1"))
        print("Python is now talking to sql")
except Exception as e:
    print(f"no connection made:{e}")