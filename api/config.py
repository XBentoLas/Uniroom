import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SQLALCHEMY_DATABASE_URI = "sqlite:///dev.db"
    SECTRET_KEY = os.getenv("secret_key", "dev_secret")
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    DB_TYPE = os.getenv("db_type", "sqlite")
    
    if DB_TYPE == "mysql":
        DB_USER = os.getenv("db_user", "root")
        DB_PASSWORD = os.getenv("db_password", "root")
        DB_HOST = os.getenv("db_host", "localhost")
        DB_PORT = os.getenv("db_port", "3306")
        DB_NAME = os.getenv("db_name", "uniroom")
        SQLALCHEMY_DATABASE_URI = f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}/{DB_NAME}"
    else:
        SQLALCHEMY_DATABASE_URI = "sqlite:///uniroom.db"