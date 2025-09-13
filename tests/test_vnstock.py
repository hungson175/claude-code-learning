#!/usr/bin/env python3
"""
Simple test to verify vnstock installation and basic functionality
"""

from vnstock import Vnstock, Listing

def test_vnstock_import():
    """Test that vnstock can be imported successfully"""
    print("✓ vnstock imported successfully")

def test_listing_symbols():
    """Test getting all symbols from the market"""
    try:
        listing = Listing()
        symbols = listing.all_symbols()
        print(f"✓ Retrieved {len(symbols)} symbols from the market")
        print(f"Sample symbols: {symbols.head(5)['symbol'].tolist()}")
        return True
    except Exception as e:
        print(f"✗ Error getting symbols: {e}")
        return False

def test_stock_data():
    """Test getting historical stock data"""
    try:
        stock = Vnstock().stock(symbol='VCB', source='VCI')
        df = stock.quote.history(start='2024-01-01', end='2024-01-31', interval='1D')
        print(f"✓ Retrieved historical data for VCB: {len(df)} records")
        print(f"Date range: {df.index.min()} to {df.index.max()}")
        return True
    except Exception as e:
        print(f"✗ Error getting stock data: {e}")
        return False

if __name__ == "__main__":
    print("Testing vnstock installation...")
    print("-" * 40)

    test_vnstock_import()

    success_count = 0
    total_tests = 2

    if test_listing_symbols():
        success_count += 1

    if test_stock_data():
        success_count += 1

    print("-" * 40)
    print(f"Test Results: {success_count}/{total_tests} tests passed")

    if success_count == total_tests:
        print("🎉 All tests passed! vnstock is working correctly.")
    else:
        print("⚠️  Some tests failed. Check the output above for details.")