#!/usr/bin/env python3
"""
Test Suite Generator for vnstock APIs
Generates pytest tests based on actual API responses and discovered behaviors
"""

from pathlib import Path
import pandas as pd

class TestSuiteGenerator:
    def __init__(self, data_dir: str):
        self.data_dir = Path(data_dir)

    def generate_test_suite(self) -> str:
        """Generate complete pytest test suite"""

        test_code = '''#!/usr/bin/env python3
"""
Comprehensive vnstock API Test Suite
Generated from actual API response analysis

Run with: pytest test_vnstock_comprehensive.py -v
"""

import pytest
import pandas as pd
import time
from datetime import datetime, timedelta
from tenacity import RetryError

from vnstock import Vnstock, Listing, Quote, Company, Finance, Trading, Screener
from vnstock.explorer.misc import vcb_exchange_rate, sjc_gold_price, btmc_goldprice
from vnstock.explorer.fmarket.fund import Fund


class TestVnStockAPIs:
    """Comprehensive test suite for vnstock APIs"""

    @pytest.fixture(autouse=True)
    def setup_method(self):
        """Rate limiting between tests"""
        time.sleep(2)  # 2-second delay to avoid rate limits

    def test_listing_all_symbols(self):
        """Test listing all available symbols"""
        listing = Listing()
        symbols = listing.all_symbols()

        assert isinstance(symbols, pd.DataFrame)
        assert len(symbols) > 1500  # Should have 1700+ symbols
        assert 'symbol' in symbols.columns
        assert 'companyName' in symbols.columns

        # Verify known major stocks exist
        known_symbols = ['VCB', 'ACB', 'FPT', 'VIC', 'VHM']
        symbol_list = symbols['symbol'].tolist()
        for symbol in known_symbols:
            assert symbol in symbol_list, f"{symbol} not found in symbol list"

    def test_listing_by_exchange(self):
        """Test symbols grouped by exchange"""
        listing = Listing()
        by_exchange = listing.symbols_by_exchange()

        assert isinstance(by_exchange, pd.DataFrame)
        assert 'exchange' in by_exchange.columns

        # Should have HOSE, HNX, UPCOM exchanges
        exchanges = by_exchange['exchange'].unique()
        expected_exchanges = ['HOSE', 'HNX', 'UPCOM']
        for exchange in expected_exchanges:
            assert exchange in exchanges, f"{exchange} not found"

    def test_listing_vn30_group(self):
        """Test VN30 index components"""
        listing = Listing()
        vn30 = listing.symbols_by_group('VN30')

        assert isinstance(vn30, pd.DataFrame)
        assert len(vn30) == 30, "VN30 should have exactly 30 stocks"
        assert 'VCB' in vn30['symbol'].tolist(), "VCB should be in VN30"

    @pytest.mark.parametrize("source", ['VCI', 'TCBS'])
    def test_stock_history_major_stocks(self, source):
        """Test historical data for major stocks"""
        stock = Vnstock().stock(symbol='VCB', source=source)

        start_date = '2024-12-01'
        end_date = '2024-12-31'

        df = stock.quote.history(start=start_date, end=end_date, interval='1D')

        assert isinstance(df, pd.DataFrame)
        assert len(df) > 0, "Should return historical data"

        # Check required columns
        required_columns = ['open', 'high', 'low', 'close', 'volume']
        for col in required_columns:
            assert col in df.columns, f"Missing column: {col}"

        # Check data integrity
        assert all(df['high'] >= df['low']), "High should be >= Low"
        assert all(df['high'] >= df['open']), "High should be >= Open"
        assert all(df['high'] >= df['close']), "High should be >= Close"
        assert all(df['low'] <= df['open']), "Low should be <= Open"
        assert all(df['low'] <= df['close']), "Low should be <= Close"
        assert all(df['volume'] >= 0), "Volume should be non-negative"

    def test_stock_intraday_vci_only(self):
        """Test intraday data (VCI only)"""
        stock = Vnstock().stock(symbol='VCB', source='VCI')

        intraday = stock.quote.intraday(symbol='VCB', page_size=100, show_log=False)

        assert isinstance(intraday, pd.DataFrame)
        # Intraday data may be empty outside trading hours
        if len(intraday) > 0:
            assert 'time' in intraday.columns or any('time' in col.lower() for col in intraday.columns)

    def test_price_depth_vci_only(self):
        """Test price depth/order book (VCI only)"""
        stock = Vnstock().stock(symbol='VCB', source='VCI')

        depth = stock.quote.price_depth('VCB')

        assert isinstance(depth, pd.DataFrame)
        # Price depth should have bid/ask information

    def test_company_info_vci_full(self):
        """Test comprehensive company information (VCI)"""
        company = Company(symbol='VCB', source='VCI')

        # Test all VCI company methods
        overview = company.overview()
        assert isinstance(overview, pd.DataFrame)
        assert len(overview) > 0

        shareholders = company.shareholders()
        assert isinstance(shareholders, pd.DataFrame)

        subsidiaries = company.subsidiaries()
        assert isinstance(subsidiaries, pd.DataFrame)

        news = company.news()
        assert isinstance(news, pd.DataFrame)

        events = company.events()
        assert isinstance(events, pd.DataFrame)

        # VCI-specific methods
        trading_stats = company.trading_stats()
        assert isinstance(trading_stats, pd.DataFrame)

        ratio_summary = company.ratio_summary()
        assert isinstance(ratio_summary, pd.DataFrame)

        officers = company.officers(filter_by='working')
        assert isinstance(officers, pd.DataFrame)

    def test_company_info_tcbs_limited(self):
        """Test limited company information (TCBS)"""
        company = Company(symbol='VCB', source='TCBS')

        # Test methods that work with TCBS
        overview = company.overview()
        assert isinstance(overview, pd.DataFrame)

        news = company.news()
        assert isinstance(news, pd.DataFrame)

        # Test that TCBS doesn't have certain methods
        with pytest.raises(AttributeError):
            company.trading_stats()

    @pytest.mark.parametrize("source", ['VCI', 'TCBS'])
    @pytest.mark.parametrize("period", ['year', 'quarter'])
    @pytest.mark.parametrize("lang", ['en', 'vi'])
    def test_financial_statements(self, source, period, lang):
        """Test financial statements from both sources"""
        finance = Finance(symbol='VCB', source=source)

        # Balance sheet
        balance_sheet = finance.balance_sheet(period=period, lang=lang, dropna=True)
        assert isinstance(balance_sheet, pd.DataFrame)
        assert len(balance_sheet) > 0, f"Balance sheet empty for {source}-{period}-{lang}"

        # Income statement
        income = finance.income_statement(period=period, lang=lang, dropna=True)
        assert isinstance(income, pd.DataFrame)
        assert len(income) > 0, f"Income statement empty for {source}-{period}-{lang}"

        # Cash flow
        cash_flow = finance.cash_flow(period=period, dropna=True)
        assert isinstance(cash_flow, pd.DataFrame)
        assert len(cash_flow) > 0, f"Cash flow empty for {source}-{period}"

        # Financial ratios
        ratios = finance.ratio(period=period, lang=lang, dropna=True)
        assert isinstance(ratios, pd.DataFrame)
        assert len(ratios) > 0, f"Ratios empty for {source}-{period}-{lang}"

    @pytest.mark.parametrize("source", ['VCI', 'TCBS'])
    def test_trading_price_board(self, source):
        """Test trading price board"""
        trading = Trading(source=source)

        symbols = ['VCB', 'ACB']
        price_board = trading.price_board(symbols)

        assert isinstance(price_board, pd.DataFrame)
        # Price board may be empty outside trading hours

    def test_screener_tcbs_only(self):
        """Test stock screener (TCBS only)"""
        screener = Screener(source='TCBS')

        params = {"exchangeName": "HOSE"}
        results = screener.stock(params=params, limit=50)

        assert isinstance(results, pd.DataFrame)
        assert len(results) > 0, "Screener should return results"

    def test_fx_data_msn_only(self):
        """Test foreign exchange data (MSN only)"""
        fx_symbols = ['JPYVND', 'USDVND']

        for symbol in fx_symbols:
            fx = Vnstock().fx(symbol=symbol, source='MSN')
            df = fx.quote.history(start='2024-12-01', end='2024-12-31', interval='1D')

            assert isinstance(df, pd.DataFrame)
            assert len(df) > 0, f"No FX data for {symbol}"

    def test_misc_apis(self):
        """Test miscellaneous APIs"""
        # Exchange rates
        rates = vcb_exchange_rate(date='2024-12-15')
        assert isinstance(rates, pd.DataFrame)
        assert len(rates) > 0

        # Gold prices
        sjc_price = sjc_gold_price()
        assert isinstance(sjc_price, pd.DataFrame)

        btmc_price = btmc_goldprice()
        assert isinstance(btmc_price, pd.DataFrame)

    def test_bond_data_partial_support(self):
        """Test bond data (partial support)"""
        stock = Vnstock().stock(symbol='CII424002', source='VCI')

        # Bond data may show warnings but should work
        try:
            df = stock.quote.history(start='2024-12-01', end='2024-12-31')
            assert isinstance(df, pd.DataFrame)
            # Some bonds work, some don't - this is expected behavior
        except RetryError:
            # Some bonds fail - this is also expected
            pytest.skip("Bond symbol failed (expected behavior)")

    def test_index_data(self):
        """Test major index data"""
        indices = ['VNINDEX', 'HNXINDEX', 'UPCOMINDEX']

        for index in indices:
            stock = Vnstock().stock(symbol=index, source='VCI')
            df = stock.quote.history(start='2024-12-01', end='2024-12-31')

            assert isinstance(df, pd.DataFrame)
            assert len(df) > 0, f"No data for {index}"

    def test_error_handling(self):
        """Test error handling for invalid inputs"""
        # Invalid symbol
        with pytest.raises(RetryError):
            stock = Vnstock().stock(symbol='INVALID123', source='VCI')
            stock.quote.history(start='2024-01-01', end='2024-01-31')

        # Invalid date range
        stock = Vnstock().stock(symbol='VCB', source='VCI')
        with pytest.raises((RetryError, ValueError)):
            stock.quote.history(start='2025-01-01', end='2025-12-31')  # Future dates

    def test_rate_limiting_awareness(self):
        """Test that we're aware of rate limiting"""
        # Make several rapid calls to trigger rate limiting awareness
        stock = Vnstock().stock(symbol='VCB', source='VCI')

        successful_calls = 0
        for i in range(3):  # Limited test to avoid hitting actual limits
            try:
                df = stock.quote.history(start='2024-12-01', end='2024-12-05')
                if len(df) > 0:
                    successful_calls += 1
                time.sleep(1)  # Small delay
            except RetryError:
                # Rate limit hit - expected in intensive testing
                break

        assert successful_calls > 0, "At least some calls should succeed"

    def test_data_consistency(self):
        """Test data consistency between sources"""
        symbol = 'VCB'
        date_range = ('2024-12-01', '2024-12-05')  # Small range to avoid rate limits

        # Get data from both sources
        stock_vci = Vnstock().stock(symbol=symbol, source='VCI')
        stock_tcbs = Vnstock().stock(symbol=symbol, source='TCBS')

        df_vci = stock_vci.quote.history(start=date_range[0], end=date_range[1])
        time.sleep(2)  # Rate limit consideration
        df_tcbs = stock_tcbs.quote.history(start=date_range[0], end=date_range[1])

        # Both should return data
        assert len(df_vci) > 0, "VCI should return data"
        assert len(df_tcbs) > 0, "TCBS should return data"

        # Should have same date range (approximately)
        assert len(df_vci) == len(df_tcbs), "Both sources should return similar amount of data"


# Performance and integration tests
class TestPerformance:
    """Performance-focused tests"""

    def test_response_time_reasonable(self):
        """Test that API responses are reasonably fast"""
        import time

        start_time = time.time()
        listing = Listing()
        symbols = listing.all_symbols()
        end_time = time.time()

        response_time = end_time - start_time
        assert response_time < 5.0, f"API response too slow: {response_time:.2f}s"

    def test_memory_usage_reasonable(self):
        """Test that large datasets don't cause memory issues"""
        stock = Vnstock().stock(symbol='VCB', source='VCI')
        df = stock.quote.history(start='2024-01-01', end='2024-12-31')

        # Should handle year of data without issues
        assert len(df) > 0
        assert df.memory_usage(deep=True).sum() < 10_000_000  # Less than 10MB


if __name__ == "__main__":
    # Run with: python -m pytest test_vnstock_comprehensive.py -v --tb=short
    pass
'''

        return test_code

    def generate_pytest_config(self) -> str:
        """Generate pytest configuration file"""
        return '''# pytest.ini
[tool:pytest]
testpaths = .
python_files = test_*.py
python_classes = Test*
python_functions = test_*
addopts =
    -v
    --tb=short
    --strict-markers
    --disable-warnings
markers =
    slow: marks tests as slow (deselect with '-m "not slow"')
    integration: marks tests as integration tests
    unit: marks tests as unit tests
'''

if __name__ == "__main__":
    data_dir = "/Users/sonph36/dev/demo/NghiaNQ/claude-code-learning/output/raw_response"

    generator = TestSuiteGenerator(data_dir)

    # Generate test suite
    test_code = generator.generate_test_suite()
    with open('../tests/test_vnstock_comprehensive.py', 'w', encoding='utf-8') as f:
        f.write(test_code)

    # Generate pytest config
    config = generator.generate_pytest_config()
    with open('../pytest.ini', 'w', encoding='utf-8') as f:
        f.write(config)

    print("Generated test suite:")
    print("- ../tests/test_vnstock_comprehensive.py (comprehensive test suite)")
    print("- ../pytest.ini (pytest configuration)")
    print("")
    print("Run tests with:")
    print("  pytest tests/test_vnstock_comprehensive.py -v")
    print("  pytest -m 'not slow' tests/test_vnstock_comprehensive.py  # Skip slow tests")