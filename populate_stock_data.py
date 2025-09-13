#!/usr/bin/env python3
"""
Populate database with real stock price data from vnstock APIs
"""

import os
import pandas as pd
from datetime import datetime, timedelta, timezone
from sqlalchemy import create_engine, text, inspect
from sqlalchemy.exc import SQLAlchemyError
from dotenv import load_dotenv
from vnstock import Vnstock, Listing

def load_database_config():
    """Load database configuration from .env file"""
    load_dotenv()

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
        print(f"⚠️  Missing database config: {missing_fields}")
        print("Using mock database connection for demonstration...")
        return None

    return db_config

def create_connection(db_config):
    """Create SQLAlchemy engine connection"""
    if not db_config:
        return None

    connection_string = (
        f"mysql+pymysql://{db_config['username']}:{db_config['password']}"
        f"@{db_config['host']}:{db_config['port']}/{db_config['database']}"
    )
    engine = create_engine(connection_string)
    return engine

def fetch_stock_data():
    """Fetch real stock data from vnstock APIs"""
    print("Fetching real stock data from vnstock APIs...")

    # Get list of symbols
    listing = Listing()
    all_symbols = listing.all_symbols()

    # Select top stocks by market cap/activity (limiting to 3 for test)
    major_stocks = ['VCB', 'ACB', 'FPT']

    # Date range - last 30 days
    end_date = datetime.now().strftime('%Y-%m-%d')
    start_date = (datetime.now() - timedelta(days=30)).strftime('%Y-%m-%d')

    stock_data = []
    symbols_data = []

    print(f"Fetching data for {len(major_stocks)} stocks from {start_date} to {end_date}")

    for i, symbol in enumerate(major_stocks, 1):
        try:
            print(f"  [{i}/{len(major_stocks)}] Fetching {symbol}...")

            # Get stock price data
            stock = Vnstock().stock(symbol=symbol, source='VCI')
            df = stock.quote.history(start=start_date, end=end_date, interval='1D')

            if len(df) > 0:
                # Add symbol and source columns
                df['symbol'] = symbol
                df['source'] = 'VCI'
                df['date'] = df['time']  # Rename for consistency

                # Select and reorder columns to match database schema
                df_clean = df[['symbol', 'source', 'date', 'open', 'high', 'low', 'close', 'volume']].copy()
                stock_data.append(df_clean)

                # Get symbol metadata
                symbol_info = all_symbols[all_symbols['symbol'] == symbol]
                if not symbol_info.empty:
                    symbols_data.append({
                        'symbol': symbol,
                        'company_name': symbol_info.iloc[0].get('organ_name', f'Company {symbol}'),
                        'exchange': 'HOSE',  # Most major stocks are on HOSE
                        'active': True
                    })

                print(f"    ✅ {symbol}: {len(df_clean)} records")
            else:
                print(f"    ⚠️  {symbol}: No data returned")

        except Exception as e:
            print(f"    ❌ {symbol}: Error - {str(e)}")
            continue

    # Combine all stock data
    if stock_data:
        combined_stock_data = pd.concat(stock_data, ignore_index=True)
        print(f"\n✅ Total stock price records: {len(combined_stock_data)}")
    else:
        combined_stock_data = pd.DataFrame()

    symbols_df = pd.DataFrame(symbols_data) if symbols_data else pd.DataFrame()

    return combined_stock_data, symbols_df

def insert_data_to_db(engine, stock_data, symbols_data):
    """Insert data into database tables"""
    print("\nInserting data into database...")

    try:
        with engine.connect() as conn:
            # Begin transaction
            trans = conn.begin()

            try:
                # Insert symbols data first
                if not symbols_data.empty:
                    symbols_data.to_sql('symbols', conn, if_exists='append', index=False, method='multi')
                    print(f"✅ Inserted {len(symbols_data)} symbols")

                # Insert stock price data
                if not stock_data.empty:
                    stock_data.to_sql('stock_prices', conn, if_exists='append', index=False, method='multi')
                    print(f"✅ Inserted {len(stock_data)} stock price records")

                # Commit transaction
                trans.commit()
                print("✅ All data inserted successfully!")

            except Exception as e:
                trans.rollback()
                raise e

    except SQLAlchemyError as e:
        print(f"❌ Database error: {e}")
        return False

    return True

def save_to_csv(stock_data, symbols_data):
    """Save data to CSV files as backup/demonstration"""
    print("\nSaving data to CSV files...")

    if not stock_data.empty:
        stock_data.to_csv('stock_prices_data.csv', index=False)
        print(f"✅ Saved {len(stock_data)} stock price records to stock_prices_data.csv")

    if not symbols_data.empty:
        symbols_data.to_csv('symbols_data.csv', index=False)
        print(f"✅ Saved {len(symbols_data)} symbols to symbols_data.csv")

def verify_data(engine=None):
    """Verify inserted data"""
    if engine is None:
        # Verify from CSV files
        print("\nVerifying data from CSV files:")
        try:
            stock_df = pd.read_csv('stock_prices_data.csv')
            symbols_df = pd.read_csv('symbols_data.csv')

            print(f"Stock prices: {len(stock_df)} records")
            print(f"Symbols: {len(symbols_df)} symbols")

            print(f"\nStock price data sample:")
            print(stock_df.head(3))

            print(f"\nSymbols data sample:")
            print(symbols_df.head(3))

        except FileNotFoundError as e:
            print(f"⚠️  CSV files not found: {e}")
        return

    # Verify from database
    print("\nVerifying data in database:")
    try:
        with engine.connect() as conn:
            # Count records
            result = conn.execute(text("SELECT COUNT(*) FROM stock_prices"))
            stock_count = result.fetchone()[0]

            result = conn.execute(text("SELECT COUNT(*) FROM symbols"))
            symbol_count = result.fetchone()[0]

            print(f"✅ Stock prices in DB: {stock_count} records")
            print(f"✅ Symbols in DB: {symbol_count} symbols")

            # Show sample data
            result = conn.execute(text("SELECT * FROM stock_prices LIMIT 3"))
            rows = result.fetchall()
            print(f"\nSample stock price records:")
            for row in rows:
                print(f"  {row}")

    except Exception as e:
        print(f"❌ Error verifying data: {e}")

def main():
    """Main function to populate stock data"""
    print("=" * 60)
    print("POPULATING STOCK DATABASE WITH REAL DATA")
    print("=" * 60)

    try:
        # Load configuration
        db_config = load_database_config()
        engine = create_connection(db_config)

        # Fetch real stock data
        stock_data, symbols_data = fetch_stock_data()

        if stock_data.empty:
            print("❌ No stock data fetched. Exiting.")
            return False

        # Save to CSV as backup
        save_to_csv(stock_data, symbols_data)

        if engine is not None:
            # Insert into database
            if insert_data_to_db(engine, stock_data, symbols_data):
                verify_data(engine)
            else:
                print("❌ Database insertion failed")
                return False
        else:
            print("\n⚠️  No database connection - data saved to CSV files only")
            verify_data()

        print("\n" + "=" * 60)
        print("✅ STOCK DATA POPULATION COMPLETE!")
        print("=" * 60)

        return True

    except Exception as e:
        print(f"\n❌ POPULATION FAILED: {e}")
        return False

if __name__ == "__main__":
    success = main()
    exit(0 if success else 1)