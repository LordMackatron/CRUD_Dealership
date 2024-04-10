# Student Prompt CRUD Dealership Exercise:

import mysql.connector
from mysql.connector import Error

import create_database_query
import table_creation_queries

def create_server_connection(host_name, user_name, user_password, db_name):
    connection = None
    try:
        connection = mysql.connector.connect(
            host = host_name,
            user = user_name,
            passwd = user_password,
            database = db_name
        )
        print("MySQL Database connection successful!!")
    except Error as err:
        print(f"Error {err}")

    return connection

def create_database(connection, query):
    cursor = connection.cursor()
    try:
        cursor.execute(query)
        print("Database Created Successfully!!")
    except Error as err:
        print(f"Error {err}")

def execute_query(connection, query):
    cursor = connection.cursor()
    try:
        cursor.execute(query)
        connection.commit()
        print("Query successful!")
    except Error as err:
        print(f"Error {err}")

connection = create_server_connection("localhost", "root", "student", "Exotic_Dealership")

execute_query(connection, table_creation_queries.create_coupe_table)
execute_query(connection, table_creation_queries.create_sedan_table)
execute_query(connection, table_creation_queries.create_truck_suv_table)
execute_query(connection, table_creation_queries.create_dealership_staff_table)
