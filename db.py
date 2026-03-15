import mysql.connector as MyConn
from config import DB_CONFIG

def get_connection():
    return MyConn.connect(**DB_CONFIG)
