# connection.py
import pyodbc
from config import Config


def get_db_connection():
    """
    Creates and returns a SQL Server database connection
    """

    try:
        connection = pyodbc.connect(Config.CONNECTION_STRING)
        return connection

    except Exception as e:
        print("Database connection error:", e)
        return None
