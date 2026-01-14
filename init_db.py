import os
import mysql.connector
from mysql.connector import Error
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def init_database():
    """Initialize MySQL database and classifications table.

    Uses environment variables if set (DB_HOST, DB_USER, DB_PASS).
    """
    host = os.environ.get('DB_HOST', 'localhost')
    user = os.environ.get('DB_USER', 'root')
    password = os.environ.get('DB_PASS', 'Shorya8650@')

    conn = None
    cursor = None
    try:
        conn = mysql.connector.connect(
            host=host,
            user=user,
            password=password
        )
        
        if conn.is_connected():
            cursor = conn.cursor()
            
            cursor.execute("CREATE DATABASE IF NOT EXISTS waste_classification")
            cursor.execute("USE waste_classification")

            cursor.execute("DROP TABLE IF EXISTS classifications")

            cursor.execute("""
                CREATE TABLE classifications (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    filename VARCHAR(255) NOT NULL,
                    predicted_class VARCHAR(50) NOT NULL,
                    confidence FLOAT NOT NULL,
                    upload_date DATETIME NOT NULL
                )
            """)
            
            conn.commit()
            logger.info("Database and tables initialized successfully")
    except Error as e:
        logger.error(f"Error initializing database: {e}")
        raise e
    finally:
        try:
            if cursor:
                cursor.close()
        except Exception:
            pass
        try:
            if conn and conn.is_connected():
                conn.close()
        except Exception:
            pass


if __name__ == "__main__":
    init_database()