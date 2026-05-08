import sqlite3
import pandas as pd
import os

def init_db():
    """
    Initialize the SQLite database.
    Creates the database directory if it doesn't exist.
    """
    db_dir = os.path.join(os.getcwd(), "database")
    if not os.path.exists(db_dir):
        os.makedirs(db_dir)
        
    db_path = os.path.join(db_dir, "analytics.db")
    conn = sqlite3.connect(db_path, check_same_thread=False)
    return conn

def save_df_to_sql(df, table_name, conn):
    """
    Save a Pandas DataFrame to the SQLite database.
    """
    # Sanitize table name for SQL
    clean_table_name = "".join([c if c.isalnum() else "_" for c in table_name]).lower()
    
    # Save to db
    df.to_sql(clean_table_name, conn, if_exists='replace', index=False)
    return clean_table_name

def get_schema(conn, table_names=None):
    """
    Extract the schema of tables in the SQLite database.
    If table_names is provided, only extracts schema for those specific tables.
    """
    cursor = conn.cursor()
    
    if table_names:
        tables = [(t,) for t in table_names]
    else:
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
        tables = cursor.fetchall()
    
    schema = {}
    for table in tables:
        table_name = table[0]
        cursor.execute(f"PRAGMA table_info({table_name});")
        columns = cursor.fetchall()
        if columns: # Ensure the table actually exists
            schema[table_name] = [col[1] for col in columns]
        
    return schema
