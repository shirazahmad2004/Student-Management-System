"""
Database connection handler for Student Management System
Author: Syed Shiraz Ahmad
"""

import mysql.connector
from mysql.connector import Error
import os
from dotenv import load_dotenv

load_dotenv()


class DatabaseConnection:
    """Manages MySQL database connections with context manager support."""

    def __init__(self):
        self.host     = os.getenv("DB_HOST",     "localhost")
        self.database = os.getenv("DB_NAME",     "student_management_db")
        self.user     = os.getenv("DB_USER",     "root")
        self.password = os.getenv("DB_PASSWORD", "")
        self.connection = None

    def connect(self):
        try:
            self.connection = mysql.connector.connect(
                host=self.host,
                database=self.database,
                user=self.user,
                password=self.password,
                autocommit=False
            )
            if self.connection.is_connected():
                return self.connection
        except Error as e:
            print(f"[DB Error] Failed to connect: {e}")
            return None

    def disconnect(self):
        if self.connection and self.connection.is_connected():
            self.connection.close()

    def __enter__(self):
        self.connect()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type:
            self.connection.rollback()
        else:
            self.connection.commit()
        self.disconnect()
