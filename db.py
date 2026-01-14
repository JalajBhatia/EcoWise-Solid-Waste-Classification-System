import os
import mysql.connector
from mysql.connector import Error
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def get_db_connection():
    """Return a MySQL connection using env overrides when available.

    Environment variables:
      - DB_HOST (default: localhost)
      - DB_USER (default: root)
      - DB_PASS (default: Shorya8650@)
      - DB_NAME (default: waste_classification)
    """
    host = os.environ.get('DB_HOST', 'localhost')
    user = os.environ.get('DB_USER', 'root')
    password = os.environ.get('DB_PASS', 'Shorya8650@')
    database = os.environ.get('DB_NAME', 'waste_classification')

    try:
        return mysql.connector.connect(
            host=host,
            user=user,
            password=password,
            database=database
        )
    except Error as e:
        logger.error(f"Database connection failed: {e}")
        raise e
