import mysql.connector
import pandas as pd


def create_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="manufacturing_db"
    )


def create_tables():

    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS predictions (
            id INT AUTO_INCREMENT PRIMARY KEY,
            timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            module VARCHAR(100),
            prediction VARCHAR(255)
        )
    """)

    conn.commit()
    cursor.close()
    conn.close()


def insert_prediction(module, prediction):

    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO predictions(module, prediction)
        VALUES(%s, %s)
    """, (module, prediction))

    conn.commit()
    cursor.close()
    conn.close()


def get_predictions():

    conn = create_connection()

    df = pd.read_sql(
        "SELECT * FROM predictions ORDER BY timestamp DESC",
        conn
    )

    conn.close()
    return df