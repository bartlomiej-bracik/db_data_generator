from others import GenInfo
from sqlalchemy import create_engine, text
from services import generator as gen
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
        connection.execute(text(create_comend(info)))
        for i in range(info.num_of_records):
             connection.execute(text(insert_comend(info)))
             connection.commit()
        result = connection.execute(text(f"SELECT * FROM {info.db_table_name} ;"))
        print(result.fetchone())
        respons_maped = result.mappings().all()
        respons_json = json.dumps(respons_maped, default=str)

        return respons_json


def create_table(info :GenInfo):
    columns = [
    Column("id", Integer, primary_key=True)
    ]
    if info.include_name:
        columns.append(Column("name", String(255)))
    if info.include_email:
        columns.append(Column("email", String(255)))
    if info.include_address:
        columns.append(Column("Address", String(255)))
    if info.include_phone_number:
        columns.append(Column("Phone number", String(255)))
    if info.include_job:
        columns.append(Column("Job", String(255)))
    

    table = Table(
        "users",
        metadata,
        *columns,
        )

def insert_comend(info: GenInfo):
    Part1_STR = ""
    Part2_STR = ""
    
    if info.include_name:
        Part1_STR += "name,"
        Part2_STR += f"\' {str(gen.generatorOfName())}\' ,"
    if info.include_email:
        Part1_STR += "email,"
        Part2_STR += f"\'{gen.generatorOfEmail()}\',"
    if info.include_address:
        Part1_STR += "address,"
        Part2_STR += f"\'{gen.generatorOfAddress()}\',"
    if info.include_phone_number:
        Part1_STR += "Phone,"
        Part2_STR += f"\'{gen.generatorOfPhoneNumber()}\' ,"
    if info.include_job:
        Part1_STR += "Job,"
        Part2_STR += f"\'{gen.generatorOfJob() } \',"
    Part1_STR = Part1_STR[:-1]
    Part2_STR = Part2_STR[:-1]

    INSERT_STR = f"INSERT INTO {info.db_table_name} ({Part1_STR}) Values ({Part2_STR});"
    print(INSERT_STR)
    return INSERT_STR


def create_comend(info: GenInfo):
    Part1_STR = ""
    Part2_STR = ""
    
    if info.include_name:
        Part1_STR += "name VARCHAR(100),"
    if info.include_email:
        Part1_STR += "email VARCHAR(255),"
    if info.include_address:
        Part1_STR += "address VARCHAR(255),"
    if info.include_phone_number:
        Part1_STR += "Phone INT(10) ,"
    if info.include_job:
        Part1_STR += "Job VARCHAR(255),"
    Part1_STR = Part1_STR[:-1]
   

    CREATE_STR = f"Create table if not exists {info.db_table_name}  (id INT AUTO_INCREMENT PRIMARY KEY, {Part1_STR} ) ;"
    return CREATE_STR