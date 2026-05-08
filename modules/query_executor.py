import pandas as pd
import sqlite3

def execute_query(query, conn):
    """
    Execute a given SQL query on the SQLite connection.
    Returns a Pandas DataFrame with the results, or an error message.
    """
    try:
        df = pd.read_sql_query(query, conn)
        return df, None
    except Exception as e:
        return None, str(e)
