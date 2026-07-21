# config.py
import os

class Config:

    SECRET_KEY = "inventory-secret-key"

    DB_DRIVER = "ODBC Driver 17 for SQL Server"
    DB_SERVER = "AIA"
    DB_DATABASE = "InventoryDB"
    DB_USERNAME = "sa"
    DB_PASSWORD = "Azad3720388591@"

    CONNECTION_STRING = (
        f"DRIVER={{{DB_DRIVER}}};"
        f"SERVER={DB_SERVER};"
        f"DATABASE={DB_DATABASE};"
        f"UID={DB_USERNAME};"
        f"PWD={DB_PASSWORD}"
    )
