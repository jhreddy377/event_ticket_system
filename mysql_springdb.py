import csv
import mysql.connector
from mysql.connector import Error
from datetime import datetime, timedelta


def get_db_connection():
    connection = None
    try:
        connection = mysql.connector.connect(
            user='admin',
            password='Jpmchase2025',
            host='127.0.0.1',
            port='3306',
            database='springdb'
        )
        if connection.is_connected():
            print("Connected to MySQL database")
    except Error as error:
        print("Error while connecting to database for job tracker:", error)
    return connection


def load_third_party(connection, file_path_csv):
    cursor = connection.cursor()

    insert_sql = """
        INSERT INTO sales (
            ticket_id,
            trans_date,
            event_id,
            event_name,
            event_date,
            event_type,
            event_city,
            customer_id,
            price,
            num_tickets
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    """

    with open(file_path_csv, mode='r', newline='', encoding='utf-8') as f:
        reader = csv.reader(f)
        

        rows = []
        for row in reader:
            ticket_id = int(row[0])
            trans_date = datetime.strptime(row[1], "%Y-%m-%d").date()
            event_id = int(row[2])
            event_name = row[3]
            event_date = datetime.strptime(row[4], "%Y-%m-%d").date()
            event_type = row[5]
            event_city = row[6]
            customer_id = int(row[7])
            price = float(row[8])
            num_tickets = int(row[9])

            rows.append((
                ticket_id,
                trans_date,
                event_id,
                event_name,
                event_date,
                event_type,
                event_city,
                customer_id,
                price,
                num_tickets
            ))

        cursor.executemany(insert_sql, rows)

    connection.commit()
    cursor.close()
    print(f"Loaded {len(rows)} records from {file_path_csv}")


def query_popular_tickets(connection):
    cursor = connection.cursor()

    # popular events by finding the most top-selling tickets for the past month.
    sql_statement = """
        SELECT
            event_name,
            SUM(num_tickets) AS total_tickets
        FROM sales
        WHERE event_date BETWEEN '2020-08-01' AND '2020-09-01'
        GROUP BY event_name
        ORDER BY total_tickets DESC;
    """

    cursor.execute(sql_statement)
    records = cursor.fetchall()
    cursor.close()
    return records


def display_popular_tickets(records):
    print("Here are the most popular tickets in the past month:\n")
    for event_name, total_tickets in records:
        print(f"- {event_name} (Total tickets sold: {total_tickets})")


def main():
    csv_path = r"C:\git\event_ticket_system-1\third_party_sales.csv"

    connection = get_db_connection()
    if not connection or not connection.is_connected():
        print("Failed to connect to database. Exiting.")
        return

    try:
        load_third_party(connection, csv_path)
        records = query_popular_tickets(connection)
        display_popular_tickets(records)
    finally:
        if connection.is_connected():
            connection.close()
            print("MySQL connection closed.")


if __name__ == "__main__":
    main()