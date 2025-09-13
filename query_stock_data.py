#!/usr/bin/env python3
"""
Query stock data from MySQL database
"""

import os
import pandas as pd
from sqlalchemy import create_engine, text
from dotenv import load_dotenv

def create_connection():
    """Create MySQL connection"""
    load_dotenv()

    connection_string = (
        f"mysql+pymysql://{os.getenv('MYSQL_USER')}:{os.getenv('MYSQL_PASSWORD')}"
        f"@{os.getenv('MYSQL_HOST')}:{os.getenv('MYSQL_PORT', '3306')}/{os.getenv('NGHIA_NQ_DB')}"
    )

    engine = create_engine(connection_string)
    return engine

def query_stock_data():
    """Query and display stock data"""
    engine = create_connection()

    print("=" * 60)
    print("QUERYING STOCK DATA FROM MySQL")
    print("=" * 60)

    with engine.connect() as conn:
        # 1. Show all symbols
        print("📊 SYMBOLS IN DATABASE:")
        symbols_df = pd.read_sql("SELECT * FROM symbols", conn)
        print(symbols_df)

        print(f"\n📈 LATEST STOCK PRICES (Last 5 records per symbol):")

        # 2. Show latest prices for each symbol
        for symbol in symbols_df['symbol']:
            print(f"\n🏢 {symbol}:")
            query = f"""
            SELECT symbol, date, open, high, low, close, volume
            FROM stock_prices
            WHERE symbol = '{symbol}'
            ORDER BY date DESC
            LIMIT 5
            """
            prices_df = pd.read_sql(query, conn)
            print(prices_df.to_string(index=False))

        # 3. Summary statistics
        print(f"\n📊 SUMMARY STATISTICS:")
        summary_query = """
        SELECT
            symbol,
            COUNT(*) as record_count,
            MIN(date) as first_date,
            MAX(date) as latest_date,
            MIN(low) as min_price,
            MAX(high) as max_price,
            AVG(volume) as avg_volume
        FROM stock_prices
        GROUP BY symbol
        """
        summary_df = pd.read_sql(summary_query, conn)
        print(summary_df.to_string(index=False))

        # 4. Show table info
        print(f"\n🗂️  TABLE INFORMATION:")
        result = conn.execute(text("SELECT COUNT(*) FROM stock_prices"))
        total_prices = result.fetchone()[0]

        result = conn.execute(text("SELECT COUNT(*) FROM symbols"))
        total_symbols = result.fetchone()[0]

        print(f"Total stock price records: {total_prices}")
        print(f"Total symbols: {total_symbols}")

if __name__ == "__main__":
    query_stock_data()