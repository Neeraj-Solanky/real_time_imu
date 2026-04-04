import pandas as pd
from db import get_connection

def get_data():
    conn = get_connection()

    query = """
        SELECT * FROM imu_table
        ORDER BY time_new DESC
        LIMIT 150;
    """

    df = pd.read_sql(query, conn)
    conn.close()
    return df