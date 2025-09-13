#!/usr/bin/env python3
"""
Create the MySQL database first
"""

import os
from sqlalchemy import create_engine, text
from dotenv import load_dotenv

def create_database():
    """Create the MySQL database"""
    load_dotenv()

    # Connect to MySQL server (without database)
    connection_string = (
        f"mysql+pymysql://{os.getenv('MYSQL_USER')}:{os.getenv('MYSQL_PASSWORD')}"
        f"@{os.getenv('MYSQL_HOST')}:{os.getenv('MYSQL_PORT', '3306')}"
    )

    print(f"Connecting to MySQL server at {os.getenv('MYSQL_HOST')}...")

    try:
        engine = create_engine(connection_string)

        with engine.connect() as conn:
            # Check MySQL version
            result = conn.execute(text("SELECT VERSION()"))
            version = result.fetchone()[0]
            print(f"✅ Connected to MySQL: {version}")

            # Create database
            db_name = os.getenv('NGHIA_NQ_DB')
            print(f"Creating database: {db_name}")

            conn.execute(text(f"CREATE DATABASE IF NOT EXISTS {db_name}"))
            print(f"✅ Database '{db_name}' created successfully!")

            # Show databases to confirm
            result = conn.execute(text("SHOW DATABASES"))
            databases = [row[0] for row in result.fetchall()]

            if db_name in databases:
                print(f"✅ Confirmed: Database '{db_name}' exists")
            else:
                print(f"❌ Database '{db_name}' not found in database list")

            conn.commit()

    except Exception as e:
        print(f"❌ Error: {e}")
        return False

    return True

if __name__ == "__main__":
    print("=" * 50)
    print("CREATING MYSQL DATABASE")
    print("=" * 50)

    if create_database():
        print("\n✅ Database creation successful!")
        print("Now you can run: python create_stock_tables.py")
    else:
        print("\n❌ Database creation failed!")