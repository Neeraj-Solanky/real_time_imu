import psycopg2

def get_connection():
    return psycopg2.connect(
        dbname="imu",
        user="postgres",
        password="Neeraj@1503",
        host="localhost",
        port="5432"
    )