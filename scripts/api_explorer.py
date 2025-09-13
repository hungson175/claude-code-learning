#!/usr/bin/env python3
"""
VnStock API Explorer
Comprehensive testing of vnstock APIs to discover real behavior vs documented behavior
"""

import json
import pandas as pd
import traceback
from datetime import datetime, timedelta
from typing import Dict, List, Any, Optional
import logging

from vnstock import Vnstock, Listing, Quote, Company, Finance, Trading, Screener
from vnstock.explorer.misc import vcb_exchange_rate, sjc_gold_price, btmc_goldprice
from vnstock.explorer.fmarket.fund import Fund

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class VnStockAPIExplorer:
    """Explore and test vnstock APIs comprehensively"""

    def __init__(self):
        self.results = {
            'endpoints_tested': {},
            'schemas': {},
            'errors_discovered': {},
            'undocumented_features': {},
            'performance_metrics': {}
        }

        # Output directory for raw responses
        self.output_dir = '/Users/sonph36/dev/demo/NghiaNQ/claude-code-learning/output/raw_response'
        import os
        os.makedirs(self.output_dir, exist_ok=True)

        # Common test symbols for different asset types
        self.test_symbols = {
            'stocks': ['VCB', 'ACB', 'FPT', 'VIC', 'VHM'],
            'bonds': ['CII424002', 'GB05F2506'],
            'futures': ['VN30F1M', 'VN30F2411'],
            'warrants': ['CFPT2314'],
            'indices': ['VNINDEX', 'HNXINDEX', 'UPCOMINDEX']
        }

        # Date ranges for testing
        self.date_ranges = {
            'recent': ('2024-01-01', '2024-01-31'),
            'year': ('2023-01-01', '2023-12-31'),
            'short': ('2024-12-01', '2024-12-31')
        }

    def safe_api_call(self, func_name: str, func, *args, **kwargs) -> Dict[str, Any]:
        """Safely execute API call and capture results"""
        start_time = datetime.now()
        result = {
            'function': func_name,
            'success': False,
            'data': None,
            'error': None,
            'execution_time': None,
            'data_shape': None,
            'columns': None,
            'data_types': None
        }

        try:
            logger.info(f"Testing {func_name}")
            data = func(*args, **kwargs)

            result['success'] = True
            result['data'] = data

            # Analyze data structure
            if isinstance(data, pd.DataFrame):
                result['data_shape'] = data.shape
                result['columns'] = list(data.columns)
                result['data_types'] = data.dtypes.to_dict()
                result['sample_data'] = data.head(3).to_dict() if len(data) > 0 else {}
                result['index_type'] = str(type(data.index))

                # Save raw DataFrame as CSV for review
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
                csv_filename = f"{func_name}_{timestamp}.csv"
                csv_path = f"{self.output_dir}/{csv_filename}"
                data.to_csv(csv_path, index=True)
                result['raw_data_file'] = csv_path

            elif isinstance(data, (list, dict)):
                result['data_type'] = type(data).__name__
                result['data_length'] = len(data) if hasattr(data, '__len__') else None

                # Save raw data as JSON for review
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
                json_filename = f"{func_name}_{timestamp}.json"
                json_path = f"{self.output_dir}/{json_filename}"
                with open(json_path, 'w', encoding='utf-8') as f:
                    json.dump(self._make_serializable(data), f, indent=2, ensure_ascii=False)
                result['raw_data_file'] = json_path

        except Exception as e:
            result['error'] = {
                'type': type(e).__name__,
                'message': str(e),
                'traceback': traceback.format_exc()
            }
            logger.error(f"Error in {func_name}: {e}")

        finally:
            result['execution_time'] = (datetime.now() - start_time).total_seconds()

        return result

    def test_listing_apis(self) -> Dict[str, Any]:
        """Test all listing-related APIs"""
        logger.info("=== Testing Listing APIs ===")
        listing = Listing()
        results = {}

        # Test basic listing functions
        test_functions = [
            ('all_symbols', listing.all_symbols, []),
            ('symbols_by_exchange', listing.symbols_by_exchange, []),
            ('symbols_by_industries', listing.symbols_by_industries, []),
            ('industries_icb', listing.industries_icb, []),
        ]

        # Test symbols by group
        groups = ['VN30', 'VNMidCap', 'VNSmallCap', 'VN100', 'ETF']
        for group in groups:
            test_functions.append((f'symbols_by_group_{group}', listing.symbols_by_group, [group]))

        for func_name, func, args in test_functions:
            results[func_name] = self.safe_api_call(func_name, func, *args)

        return results

    def test_quote_apis(self) -> Dict[str, Any]:
        """Test quote/price APIs for different asset types"""
        logger.info("=== Testing Quote APIs ===")
        results = {}

        # Test different sources
        sources = ['VCI', 'TCBS']

        for source in sources:
            for asset_type, symbols in self.test_symbols.items():
                for symbol in symbols[:2]:  # Test first 2 symbols of each type
                    try:
                        stock = Vnstock().stock(symbol=symbol, source=source)

                        # Test history with different intervals
                        intervals = ['1D', '1W'] if asset_type != 'indices' else ['1D']

                        for interval in intervals:
                            func_name = f'history_{source}_{asset_type}_{symbol}_{interval}'
                            start, end = self.date_ranges['short']

                            results[func_name] = self.safe_api_call(
                                func_name,
                                stock.quote.history,
                                start=start, end=end, interval=interval
                            )

                        # Test intraday (only for stocks)
                        if asset_type == 'stocks':
                            func_name = f'intraday_{source}_{symbol}'
                            results[func_name] = self.safe_api_call(
                                func_name,
                                stock.quote.intraday,
                                symbol=symbol, page_size=100, show_log=False
                            )

                        # Test price depth (only for stocks)
                        if asset_type == 'stocks':
                            func_name = f'price_depth_{source}_{symbol}'
                            results[func_name] = self.safe_api_call(
                                func_name,
                                stock.quote.price_depth,
                                symbol
                            )

                    except Exception as e:
                        logger.error(f"Error testing {symbol} with {source}: {e}")

        return results

    def test_company_apis(self) -> Dict[str, Any]:
        """Test company information APIs"""
        logger.info("=== Testing Company APIs ===")
        results = {}

        # Test with different sources
        sources = ['VCI', 'TCBS']
        test_symbols = ['VCB', 'FPT']

        for source in sources:
            for symbol in test_symbols:
                try:
                    company = Company(symbol=symbol, source=source)

                    company_functions = [
                        ('overview', company.overview, []),
                        ('shareholders', company.shareholders, []),
                        ('subsidiaries', company.subsidiaries, []),
                        ('news', company.news, []),
                        ('events', company.events, []),
                        ('trading_stats', company.trading_stats, []),
                        ('ratio_summary', company.ratio_summary, []),
                    ]

                    # VCI-specific functions
                    if source == 'VCI':
                        company_functions.extend([
                            ('affiliate', company.affiliate, []),
                            ('officers_working', company.officers, [], {'filter_by': 'working'}),
                            ('officers_all', company.officers, [], {'filter_by': 'all'}),
                        ])

                    for func_name, func, args, kwargs in [(f[0], f[1], f[2], f[3] if len(f) > 3 else {}) for f in company_functions]:
                        full_func_name = f'company_{func_name}_{source}_{symbol}'
                        results[full_func_name] = self.safe_api_call(
                            full_func_name, func, *args, **kwargs
                        )

                except Exception as e:
                    logger.error(f"Error testing company {symbol} with {source}: {e}")

        return results

    def test_finance_apis(self) -> Dict[str, Any]:
        """Test financial statement APIs"""
        logger.info("=== Testing Finance APIs ===")
        results = {}

        sources = ['VCI', 'TCBS']
        test_symbols = ['VCB', 'ACB']
        periods = ['year', 'quarter']
        languages = ['vi', 'en']

        for source in sources:
            for symbol in test_symbols:
                try:
                    finance = Finance(symbol=symbol, source=source)

                    for period in periods:
                        for lang in languages:
                            # Test financial statements
                            statements = [
                                ('balance_sheet', finance.balance_sheet),
                                ('income_statement', finance.income_statement),
                                ('cash_flow', finance.cash_flow),
                                ('ratio', finance.ratio),
                            ]

                            for stmt_name, stmt_func in statements:
                                func_name = f'finance_{stmt_name}_{source}_{symbol}_{period}_{lang}'

                                results[func_name] = self.safe_api_call(
                                    func_name,
                                    stmt_func,
                                    period=period, lang=lang, dropna=True
                                )

                except Exception as e:
                    logger.error(f"Error testing finance {symbol} with {source}: {e}")

        return results

    def test_trading_apis(self) -> Dict[str, Any]:
        """Test trading/market data APIs"""
        logger.info("=== Testing Trading APIs ===")
        results = {}

        sources = ['VCI', 'TCBS']

        for source in sources:
            try:
                trading = Trading(source=source)

                # Test price board with different symbol combinations
                symbol_lists = [
                    ['VCB'],
                    ['VCB', 'ACB'],
                    ['VCB', 'ACB', 'FPT', 'VIC'],
                    self.test_symbols['stocks']
                ]

                for i, symbols in enumerate(symbol_lists):
                    func_name = f'price_board_{source}_set_{i+1}'
                    results[func_name] = self.safe_api_call(
                        func_name,
                        trading.price_board,
                        symbols
                    )

            except Exception as e:
                logger.error(f"Error testing trading with {source}: {e}")

        return results

    def test_screener_apis(self) -> Dict[str, Any]:
        """Test stock screener APIs"""
        logger.info("=== Testing Screener APIs ===")
        results = {}

        try:
            screener = Screener(source='TCBS')

            # Test different screening parameters
            screening_params = [
                {"exchangeName": "HOSE"},
                {"exchangeName": "HNX"},
                {"exchangeName": "UPCOM"},
                {"exchangeName": "HOSE,HNX,UPCOM"},
            ]

            limits = [10, 100, 500]

            for i, params in enumerate(screening_params):
                for limit in limits:
                    func_name = f'screener_param_set_{i+1}_limit_{limit}'
                    results[func_name] = self.safe_api_call(
                        func_name,
                        screener.stock,
                        params=params, limit=limit
                    )

        except Exception as e:
            logger.error(f"Error testing screener: {e}")

        return results

    def test_misc_apis(self) -> Dict[str, Any]:
        """Test miscellaneous APIs (exchange rates, gold prices, etc.)"""
        logger.info("=== Testing Miscellaneous APIs ===")
        results = {}

        # Test exchange rates
        test_dates = ['2024-01-15', '2024-12-15']
        for date in test_dates:
            func_name = f'vcb_exchange_rate_{date}'
            results[func_name] = self.safe_api_call(
                func_name,
                vcb_exchange_rate,
                date=date
            )

        # Test gold prices
        results['sjc_gold_price'] = self.safe_api_call(
            'sjc_gold_price',
            sjc_gold_price
        )

        results['btmc_gold_price'] = self.safe_api_call(
            'btmc_gold_price',
            btmc_goldprice
        )

        # Test fund listing
        try:
            fund = Fund()
            results['fund_listing'] = self.safe_api_call(
                'fund_listing',
                fund.listing
            )
        except Exception as e:
            logger.error(f"Error testing fund: {e}")

        return results

    def test_fx_apis(self) -> Dict[str, Any]:
        """Test foreign exchange APIs"""
        logger.info("=== Testing FX APIs ===")
        results = {}

        fx_symbols = ['JPYVND', 'USDVND', 'EURVND']
        source = 'MSN'

        for symbol in fx_symbols:
            try:
                fx = Vnstock().fx(symbol=symbol, source=source)
                start, end = self.date_ranges['short']

                func_name = f'fx_history_{symbol}_{source}'
                results[func_name] = self.safe_api_call(
                    func_name,
                    fx.quote.history,
                    start=start, end=end, interval='1D'
                )

            except Exception as e:
                logger.error(f"Error testing FX {symbol}: {e}")

        return results

    def run_comprehensive_test(self) -> Dict[str, Any]:
        """Run all API tests and collect results"""
        logger.info("Starting comprehensive vnstock API exploration...")

        all_results = {}

        # Run all test categories
        test_categories = [
            ('listing', self.test_listing_apis),
            ('quote', self.test_quote_apis),
            ('company', self.test_company_apis),
            ('finance', self.test_finance_apis),
            ('trading', self.test_trading_apis),
            ('screener', self.test_screener_apis),
            ('misc', self.test_misc_apis),
            ('fx', self.test_fx_apis),
        ]

        for category, test_func in test_categories:
            logger.info(f"\n{'='*50}")
            logger.info(f"Testing {category.upper()} APIs")
            logger.info(f"{'='*50}")

            try:
                all_results[category] = test_func()
            except Exception as e:
                logger.error(f"Critical error in {category} tests: {e}")
                all_results[category] = {'critical_error': str(e)}

        # Store results
        self.results['endpoints_tested'] = all_results

        return all_results

    def analyze_schemas(self) -> Dict[str, Any]:
        """Analyze data schemas for SQL database design"""
        logger.info("=== Analyzing Data Schemas ===")
        schemas = {}

        for category, tests in self.results['endpoints_tested'].items():
            schemas[category] = {}

            for test_name, result in tests.items():
                if result['success'] and result['data'] is not None:
                    if isinstance(result['data'], pd.DataFrame) and len(result['data']) > 0:
                        schema = {
                            'table_name': f"{category}_{test_name}",
                            'columns': {},
                            'sample_values': {},
                            'nullable_columns': [],
                            'data_types': result.get('data_types', {}),
                            'shape': result.get('data_shape', (0, 0))
                        }

                        df = result['data']

                        # Analyze each column
                        for col in df.columns:
                            dtype = str(df[col].dtype)
                            null_count = df[col].isnull().sum()
                            unique_count = df[col].nunique()

                            schema['columns'][col] = {
                                'pandas_dtype': dtype,
                                'sql_type': self._pandas_to_sql_type(dtype),
                                'nullable': null_count > 0,
                                'unique_values': unique_count,
                                'null_percentage': (null_count / len(df)) * 100 if len(df) > 0 else 0
                            }

                            # Sample values (non-null)
                            non_null_values = df[col].dropna()
                            if len(non_null_values) > 0:
                                schema['sample_values'][col] = non_null_values.head(3).tolist()

                        schemas[category][test_name] = schema

        self.results['schemas'] = schemas
        return schemas

    def _pandas_to_sql_type(self, pandas_dtype: str) -> str:
        """Convert pandas dtype to SQL type"""
        dtype_mapping = {
            'object': 'TEXT',
            'int64': 'BIGINT',
            'int32': 'INTEGER',
            'float64': 'DECIMAL',
            'float32': 'REAL',
            'bool': 'BOOLEAN',
            'datetime64[ns]': 'TIMESTAMP',
            'category': 'TEXT'
        }

        # Handle complex dtypes
        if 'datetime' in pandas_dtype:
            return 'TIMESTAMP'
        elif 'int' in pandas_dtype:
            return 'INTEGER'
        elif 'float' in pandas_dtype:
            return 'DECIMAL'
        elif 'object' in pandas_dtype:
            return 'TEXT'

        return dtype_mapping.get(pandas_dtype, 'TEXT')

    def save_results(self):
        """Save all exploration results to files"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        # Save raw results
        with open(f'../docs/api-exploration-results-{timestamp}.json', 'w', encoding='utf-8') as f:
            # Convert non-serializable objects
            serializable_results = self._make_serializable(self.results)
            json.dump(serializable_results, f, indent=2, ensure_ascii=False)

        logger.info(f"Results saved to ../docs/api-exploration-results-{timestamp}.json")

    def _make_serializable(self, obj):
        """Convert objects to JSON-serializable format"""
        if isinstance(obj, dict):
            return {k: self._make_serializable(v) for k, v in obj.items()}
        elif isinstance(obj, list):
            return [self._make_serializable(item) for item in obj]
        elif isinstance(obj, pd.DataFrame):
            return obj.to_dict()
        elif isinstance(obj, (pd.Series, pd.Index)):
            return obj.tolist()
        elif hasattr(obj, 'isoformat'):  # datetime objects
            return obj.isoformat()
        elif hasattr(obj, '__dict__'):  # Custom objects
            return str(obj)
        else:
            return obj


if __name__ == "__main__":
    explorer = VnStockAPIExplorer()

    # Run comprehensive testing
    results = explorer.run_comprehensive_test()

    # Analyze schemas
    schemas = explorer.analyze_schemas()

    # Save results
    explorer.save_results()

    # Print summary
    print("\n" + "="*60)
    print("API EXPLORATION SUMMARY")
    print("="*60)

    total_tests = 0
    successful_tests = 0

    for category, tests in results.items():
        category_success = 0
        category_total = len(tests)

        for test_name, result in tests.items():
            total_tests += 1
            if isinstance(result, dict) and result.get('success', False):
                successful_tests += 1
                category_success += 1

        print(f"{category.upper()}: {category_success}/{category_total} tests passed")

    print(f"\nOVERALL: {successful_tests}/{total_tests} tests passed")
    print(f"Success rate: {(successful_tests/total_tests)*100:.1f}%")