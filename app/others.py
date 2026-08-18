from pydantic import BaseModel

class GenInfo(BaseModel):
    db_name: str
    db_login:str
    db_password:str
    db_table_name:str
    db_address: str | None = None
    db_port: str | None = None
    num_of_records: int
    include_name: bool
    include_email: bool
    include_address: bool
    include_phone_number:bool
    include_job: bool
