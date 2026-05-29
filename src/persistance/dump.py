import pandas as pd
from src.persistance.db_manager.DbManger import DBManager
from config import SQLITE_DB_PATH

db = DBManager(SQLITE_DB_PATH)

csv_data = pd.read_csv("./ws/data/sales_data_sample.csv", encoding="latin-1", sep=",")

csv_data.to_sql(
    SQLITE_DB_PATH,
    db.get_connection(),
    if_exists="replace",
    index=False
)

