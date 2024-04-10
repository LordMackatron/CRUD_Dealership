# Student Prompt CRUD Dealership Exercise:

import mysql.connector
from mysql.connector import Error

import create_database_query

def create_server_connection(host_name, user_name, user_password):
    connection = None
    try:
        connection = mysql.connector.connect(
            host = host_name,
            user = user_name,
            passwd = user_password,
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

connection = create_server_connection("localhost", "root", "student")

create_database(connection, create_database_query.create_database_query)
