#!/usr/bin/env python3
"""
Step 3: Create database tables for stock prices using SQLAlchemy
"""

import os
from datetime import datetime, timezone
from sqlalchemy import create_engine, MetaData, Table, Column, String, BigInteger, DateTime, Boolean, text, inspect
from sqlalchemy.types import DECIMAL
from sqlalchemy.exc import SQLAlchemyError
from dotenv import load_dotenv

def load_database_config():
    """Load database configuration from .env file"""

    # Load .env file
    load_dotenv()

    # Get MySQL database credentials
    db_config = {
        'host': os.getenv('MYSQL_HOST'),
        'port': os.getenv('MYSQL_PORT', '3306'),
        'database': os.getenv('NGHIA_NQ_DB'),
        'username': os.getenv('MYSQL_USER'),
        'password': os.getenv('MYSQL_PASSWORD')
    }

    # Validate required fields
    required_fields = ['host', 'database', 'username', 'password']
    missing_fields = [field for field in required_fields if not db_config[field]]

    if missing_fields:
        raise ValueError(f"Missing required database configuration: {missing_fields}")

    return db_config

def create_connection(db_config):
    """Create SQLAlchemy engine connection"""

    connection_string = (
        f"mysql+pymysql://{db_config['username']}:{db_config['password']}"
        f"@{db_config['host']}:{db_config['port']}/{db_config['database']}"
    )

    engine = create_engine(connection_string, echo=True)  # echo=True for SQL logging
    return engine

def define_stock_tables(metadata):
    """Define stock price table schemas"""

    # Main stock prices table (unified for all sources)
    stock_prices = Table(
        'stock_prices',
        metadata,
        Column('id', BigInteger, primary_key=True, autoincrement=True),
        Column('symbol', String(20), nullable=False, index=True),
        Column('source', String(10), nullable=False),  # VCI, TCBS, etc.
        Column('date', DateTime, nullable=False, index=True),
        Column('open', DECIMAL(15, 4), nullable=False),
        Column('high', DECIMAL(15, 4), nullable=False),
        Column('low', DECIMAL(15, 4), nullable=False),
        Column('close', DECIMAL(15, 4), nullable=False),
        Column('volume', BigInteger, nullable=False),
        Column('created_at', DateTime, default=lambda: datetime.now(timezone.utc)),
        Column('updated_at', DateTime, default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc))
    )

    # Table for symbols list
    symbols = Table(
        'symbols',
        metadata,
        Column('id', BigInteger, primary_key=True, autoincrement=True),
        Column('symbol', String(20), nullable=False, unique=True),
        Column('company_name', String(500), nullable=True),
        Column('exchange', String(20), nullable=True),
        Column('sector', String(100), nullable=True),
        Column('industry', String(100), nullable=True),
        Column('active', Boolean, default=True),
        Column('created_at', DateTime, default=lambda: datetime.now(timezone.utc)),
        Column('updated_at', DateTime, default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc))
    )

    return {
        'stock_prices': stock_prices,
        'symbols': symbols
    }

def test_connection(engine):
    """Test database connection"""

    print("Testing database connection...")
    try:
        with engine.connect() as conn:
            result = conn.execute(text("SELECT VERSION()"))
            version = result.fetchone()[0]
            print(f"✅ Database connection successful!")
            print(f"   MySQL version: {version}")
            return True
    except Exception as e:
        print(f"❌ Database connection failed: {e}")
        return False

def create_tables(engine, tables):
    """Create tables in database"""

    print("\nCreating database tables...")

    try:
        # Get table metadata
        metadata = tables['stock_prices'].metadata

        # Check existing tables
        inspector = inspect(engine)
        existing_tables = inspector.get_table_names()

        print(f"Existing tables: {existing_tables}")

        # Create tables
        metadata.create_all(engine)

        print("✅ Tables created successfully!")

        # Verify tables were created
        inspector = inspect(engine)
        new_tables = inspector.get_table_names()
        created_tables = [t for t in new_tables if t not in existing_tables]

        print(f"Newly created tables: {created_tables}")

        # Show table details
        for table_name in ['stock_prices', 'symbols']:
            if table_name in new_tables:
                columns = inspector.get_columns(table_name)
                print(f"\nTable '{table_name}' structure:")
                for col in columns:
                    print(f"  - {col['name']}: {col['type']} {'(PK)' if col.get('primary_key') else ''}")

        return True

    except SQLAlchemyError as e:
        print(f"❌ Error creating tables: {e}")
        return False

def test_insert_sample_data(engine, tables):
    """Test inserting sample data"""

    print("\nTesting sample data insertion...")

    try:
        with engine.connect() as conn:
            # Test inserting into symbols table
            symbols_insert = tables['symbols'].insert().values(
                symbol='TEST',
                company_name='Test Company',
                exchange='TEST',
                sector='Technology',
                industry='Software',
                active=True
            )

            result = conn.execute(symbols_insert)
            symbol_id = result.inserted_primary_key[0]

            print(f"✅ Sample symbol inserted with ID: {symbol_id}")

            # Test inserting into stock_prices table
            price_insert = tables['stock_prices'].insert().values(
                symbol='TEST',
                source='VCI',
                date=datetime(2025, 9, 13),
                open=100.00,
                high=105.50,
                low=99.75,
                close=103.25,
                volume=1000000
            )

            result = conn.execute(price_insert)
            price_id = result.inserted_primary_key[0]

            print(f"✅ Sample stock price inserted with ID: {price_id}")

            # Commit transaction
            conn.commit()

            # Test querying data
            select_query = text("SELECT * FROM stock_prices WHERE symbol = 'TEST'")
            result = conn.execute(select_query)
            rows = result.fetchall()

            print(f"✅ Successfully queried {len(rows)} records")

            # Clean up test data
            conn.execute(text("DELETE FROM stock_prices WHERE symbol = 'TEST'"))
            conn.execute(text("DELETE FROM symbols WHERE symbol = 'TEST'"))
            conn.commit()

            print("✅ Test data cleaned up successfully")

        return True

    except Exception as e:
        print(f"❌ Error testing data operations: {e}")
        return False

def main():
    """Main function to create stock price database tables"""

    print("=" * 60)
    print("CREATING STOCK PRICE DATABASE TABLES")
    print("=" * 60)

    try:
        # Step 1: Load configuration
        print("Step 1: Loading database configuration...")
        db_config = load_database_config()
        print(f"✅ Configuration loaded for database: {db_config['database']}@{db_config['host']}")

        # Step 2: Create connection
        print("\nStep 2: Creating database connection...")
        engine = create_connection(db_config)

        # Step 3: Test connection
        if not test_connection(engine):
            return False

        # Step 4: Define tables
        print("\nStep 3: Defining table schemas...")
        metadata = MetaData()
        tables = define_stock_tables(metadata)
        print(f"✅ Defined {len(tables)} tables: {list(tables.keys())}")

        # Step 5: Create tables
        print("\nStep 4: Creating tables in database...")
        if not create_tables(engine, tables):
            return False

        # Step 6: Test operations
        print("\nStep 5: Testing database operations...")
        if not test_insert_sample_data(engine, tables):
            return False

        print("\n" + "=" * 60)
        print("✅ DATABASE SETUP COMPLETE!")
        print("=" * 60)
        print("Tables created successfully:")
        print("  - stock_prices: Main table for historical price data")
        print("  - symbols: Master table for stock symbols and metadata")
        print("\nNext steps:")
        print("  - Load actual stock price data from vnstock APIs")
        print("  - Set up data pipeline for regular updates")
        print("  - Create indexes for query optimization")

        return True

    except Exception as e:
        print(f"\n❌ SETUP FAILED: {e}")
        return False

if __name__ == "__main__":
    success = main()
    exit(0 if success else 1)