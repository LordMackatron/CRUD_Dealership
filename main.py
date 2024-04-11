# Student Prompt CRUD Dealership Exercise:

import mysql.connector
from mysql.connector import Error

import create_database_query
import table_creation_queries
import populating_dealership_data_tables
import reading_data_table_queries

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

def read_query(connection, query):
    cursor = connection.cursor()
    result = None
    try:
        cursor.execute(query)
        result = cursor.fetchall()
        return result
    except Error as err:
        print(f"Error {err}")

connection = create_server_connection("localhost", "root", "student", "Exotic_Dealership")

coupe_models = read_query(connection, reading_data_table_queries.display_coupe_models_table)
for coupe_data in coupe_models:
    print(coupe_data)
print()

sedan_models = read_query(connection, reading_data_table_queries.display_sedan_table)
for sedan_data in sedan_models:
    print(sedan_data)
print()

truck_suv_models = read_query(connection, reading_data_table_queries.display_truck_suv_table)
for truck_suv_data in truck_suv_models:
    print(truck_suv_data)
print()

dealership_staff = read_query(connection, reading_data_table_queries.display_dealership_Staff_table)
for staff_data in dealership_staff:
    print(staff_data)
print()



