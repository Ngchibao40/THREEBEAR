import pyodbc
from app.settings import CONN_STR

def get_connection():
    return pyodbc.connect(CONN_STR)
