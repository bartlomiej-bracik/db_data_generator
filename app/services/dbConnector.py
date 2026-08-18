from others import GenInfo
from sqlalchemy import create_engine, text
import json
def connection(info: GenInfo):
    DATABASE_URL = "mysql+pymysql://"+info.db_login+":"+info.db_password+"@"+info.db_address+":"+info.db_port#+"/"+info.db_name
    engine = create_engine(DATABASE_URL)
    with engine.connect() as connection:
        connection.execute(text(f"CREATE DATABASE IF NOT EXISTS {info.db_name}"))
    print("adres to "+DATABASE_URL)
    DATABASE_URL += f"/{info.db_name}"
    engine = create_engine(DATABASE_URL)

    with engine.connect() as connection:
        print("Połączono z MySQL!")
        result = connection.execute(text("SELECT NOW()"))
        print(result.fetchone())
        respons_maped = result.mappings().all()
        respons_json = json.dumps(respons_maped, default=str)

        return result
