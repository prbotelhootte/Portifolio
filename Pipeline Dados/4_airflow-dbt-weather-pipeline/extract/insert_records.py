from api_request import fetch_data
import psycopg2

def connect_to_db():
    print('Connecting to the PostgreSQL database...')
    try:
        conn = psycopg2.connect(
            host='db',
            port=5432,
            database='db',
            user='db_user',
            password='db_password'
        )
        return conn
    except psycopg2.Error as e:
        print(f'Error connecting to the PostgreSQL database: {e}')
        raise


def create_table(conn):
    print('Creating table if not exists...')
    try:
        cursor = conn.cursor()
        cursor.execute("""
            CREATE SCHEMA IF NOT EXISTS dev;
            CREATE TABLE IF NOT EXISTS dev.raw_weather_data (
                id SERIAL PRIMARY KEY,
                city TEXT,
                temperature FLOAT,
                weather_descriptions TEXT,
                wind_speed FLOAT,
                time TIMESTAMP,
                inserted_at TIMESTAMP DEFAULT NOW(),
                utc_offset TEXT
            );
            """)
        conn.commit()
        print('Table created successfully.')
    except psycopg2.Error as e:
        print(f'Error creating table: {e}')
        raise
    

def insert_records(conn, data):
    print('Inserting weather data into the database...')
    location = data['location']
    weather = data['current']
    
    try:
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO dev.raw_weather_data (
                city,
                temperature,
                weather_descriptions,
                wind_speed,
                time,
                inserted_at,
                utc_offset
            ) VALUES (%s, %s, %s, %s, %s, NOW(), %s)
            """, (
                location['name'],
                weather['temperature'],
                weather['weather_descriptions'][0],
                weather['wind_speed'],
                location['localtime'],
                location['utc_offset']
            ))
        conn.commit()
        print('Data inserted successfully.')
    except psycopg2.Error as e:
        print(f'Error inserting data: {e}')      
        raise  

def main():
    conn = None
    try:
        data = fetch_data()
        print('API response:', data)
        conn = connect_to_db()
        create_table(conn)
        insert_records(conn, data)
    except Exception as e:
        print(f'An error occurred during execution: {e}')
    finally:
        if conn is not None:
            conn.close() 
            print('Database connection closed.')
