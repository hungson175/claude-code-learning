#!/usr/bin/env python3
"""
Step 1: Test stock price APIs with several symbols to verify functionality
"""

import pandas as pd
from datetime import datetime, timedelta
from vnstock import Vnstock

def test_stock_prices():
    """Test stock price APIs with multiple symbols"""

    # Test symbols - major Vietnamese stocks
    test_symbols = ['VCB', 'ACB', 'FPT', 'VIC', 'VHM', 'MSN', 'TCB']

    # Date range for testing (last 30 days)
    end_date = datetime.now().strftime('%Y-%m-%d')
    start_date = (datetime.now() - timedelta(days=30)).strftime('%Y-%m-%d')

    print("=" * 60)
    print("TESTING STOCK PRICE APIs")
    print("=" * 60)
    print(f"Date range: {start_date} to {end_date}")
    print(f"Test symbols: {', '.join(test_symbols)}")
    print()

    results = {}

    for symbol in test_symbols:
        print(f"Testing {symbol}...")
        try:
            # Test with VCI source
            stock = Vnstock().stock(symbol=symbol, source='VCI')
            df = stock.quote.history(start=start_date, end=end_date, interval='1D')

            if len(df) > 0:
                print(f"✅ {symbol}: {len(df)} records retrieved")
                print(f"   Columns: {list(df.columns)}")
                print(f"   Date range: {df.index.min()} to {df.index.max()}")
                print(f"   Sample data:")
                print(f"   {df.head(1).to_dict()}")

                # Store result for analysis
                results[symbol] = {
                    'success': True,
                    'records': len(df),
                    'columns': list(df.columns),
                    'data_types': df.dtypes.to_dict(),
                    'sample_row': df.head(1).to_dict(),
                    'date_range': (str(df.index.min()), str(df.index.max()))
                }
            else:
                print(f"⚠️ {symbol}: No data returned")
                results[symbol] = {'success': False, 'error': 'No data returned'}

        except Exception as e:
            print(f"❌ {symbol}: Error - {str(e)}")
            results[symbol] = {'success': False, 'error': str(e)}

        print()

    # Summary
    successful_calls = sum(1 for r in results.values() if r.get('success', False))
    print("=" * 60)
    print("SUMMARY")
    print("=" * 60)
    print(f"Total symbols tested: {len(test_symbols)}")
    print(f"Successful calls: {successful_calls}")
    print(f"Failed calls: {len(test_symbols) - successful_calls}")

    if successful_calls > 0:
        print(f"\nSchema Analysis (from successful calls):")
        # Get schema from first successful call
        first_success = next(r for r in results.values() if r.get('success', False))
        print(f"Standard columns: {first_success['columns']}")
        print(f"Data types: {first_success['data_types']}")

    return results

if __name__ == "__main__":
    results = test_stock_prices()

    # Save results for reference
    import json
    with open('stock_price_test_results.json', 'w') as f:
        json.dump(results, f, indent=2, default=str)