# VnStock Enhanced API Documentation
*Based on real API testing and behavior analysis*

## 🚨 Critical Production Considerations

### Rate Limiting
- **VCI**: ~48 second cooldown after sustained requests (4+ minutes)
- **TCBS**: More lenient, but has method limitations
- **Recommendation**: Max 1 request per 2-3 seconds for production

### Error Handling
```python
from tenacity import RetryError

try:
    data = stock.quote.history(symbol='INVALID', start='2024-01-01', end='2024-01-31')
except RetryError as e:
    # vnstock wraps original errors in RetryError
    print(f"API call failed: {e}")
```

---

## 📊 Data Sources Compatibility Matrix

| API Category | VCI | TCBS | MSN | Notes |
|-------------|-----|------|-----|-------|
| **Stock History** | ✅ Full | ✅ Full | ❌ No | TCBS = VCI performance |
| **Stock Intraday** | ✅ Yes | ❌ No | ❌ No | VCI only |
| **Price Depth** | ✅ Yes | ❌ No | ❌ No | VCI only |
| **Bonds** | ⚠️ Limited | ❌ No | ❌ No | Some bonds fail |
| **Futures** | ⚠️ Limited | ❌ No | ❌ No | Many symbols fail |
| **Indices** | ✅ Full | 🔄 Auto-fallback | ❌ No | TCBS uses VCI data |
| **Company Info** | ✅ Full | ⚠️ Limited | ❌ No | Missing methods in TCBS |
| **Financial Statements** | ✅ Full | ✅ Full | ❌ No | Both sources work |
| **FX Rates** | ❌ No | ❌ No | ✅ Yes | MSN only |

---

## 🏗️ API Categories & Real Behavior

### 1. Listing APIs
**Source**: VCI (TCBS auto-fallbacks to VCI)

```python
from vnstock import Listing
listing = Listing()

# ✅ WORKS: All listing functions
symbols = listing.all_symbols()  # 1,719+ symbols
by_exchange = listing.symbols_by_exchange()
by_industry = listing.symbols_by_industries()
icb_codes = listing.industries_icb()

# ✅ WORKS: Market groups
vn30 = listing.symbols_by_group('VN30')        # 30 symbols
midcap = listing.symbols_by_group('VNMidCap')  # 70 symbols
smallcap = listing.symbols_by_group('VNSmallCap')  # 191 symbols
vn100 = listing.symbols_by_group('VN100')      # 100 symbols
etfs = listing.symbols_by_group('ETF')         # 16 symbols
```

**Schema**: All return DataFrames with columns: `symbol`, `company_name`, `exchange`, `industry_*`

### 2. Quote APIs (Historical & Real-time)

#### Historical Data
```python
from vnstock import Vnstock

# ✅ RELIABLE: Stock historical data
stock = Vnstock().stock(symbol='VCB', source='VCI')  # or 'TCBS'
df = stock.quote.history(start='2024-01-01', end='2024-12-31', interval='1D')

# DataFrame structure:
# Index: DatetimeIndex
# Columns: open, high, low, close, volume, tradingValue
# Attributes: df.name (symbol), df.category (asset type)
```

**Supported Intervals**: `'1D'`, `'1W'`, `'1M'` (daily most reliable)

#### Real-time Data (VCI Only)
```python
# ✅ WORKS: Intraday tick data
intraday = stock.quote.intraday(symbol='VCB', page_size=1000, show_log=False)
# Returns: time, volume, price data

# ✅ WORKS: Order book depth
depth = stock.quote.price_depth('VCB')
# Returns: bid/ask prices and volumes
```

#### Asset Type Support
```python
# ✅ RELIABLE: Major stocks
history = stock.quote.history(symbol='VCB', start='2024-01-01', end='2024-12-31')

# ⚠️ PARTIAL: Some bonds work
history = stock.quote.history(symbol='CII424002', start='2024-01-01', end='2024-12-31')
# Note: Shows warnings but returns data

# ❌ UNRELIABLE: Many futures fail
# history = stock.quote.history(symbol='VN30F2411', ...)  # Often fails

# ✅ RELIABLE: Major indices
history = stock.quote.history(symbol='VNINDEX', start='2024-01-01', end='2024-12-31')
```

### 3. Company APIs

**VCI Full Support**:
```python
from vnstock import Company
company = Company(symbol='VCB', source='VCI')

# ✅ ALL WORK with VCI:
overview = company.overview()           # Company profile
shareholders = company.shareholders()   # Ownership structure
subsidiaries = company.subsidiaries()  # Subsidiary companies
officers = company.officers(filter_by='working')  # Management ('working'|'all'|'resigned')
news = company.news()                  # Latest news
events = company.events()              # Corporate events
trading_stats = company.trading_stats()  # Trading statistics
ratio_summary = company.ratio_summary()  # Key ratios
affiliate = company.affiliate()        # Affiliated companies (VCI only)
```

**TCBS Limited Support**:
```python
company = Company(symbol='VCB', source='TCBS')

# ✅ WORKS:
overview = company.overview()
shareholders = company.shareholders()
subsidiaries = company.subsidiaries()
news = company.news()
events = company.events()

# ❌ NOT AVAILABLE in TCBS:
# trading_stats(), ratio_summary(), affiliate(), officers()
```

### 4. Financial Statement APIs

**Both VCI & TCBS Support**:
```python
from vnstock import Finance
finance = Finance(symbol='VCB', source='VCI')  # or 'TCBS'

# ✅ ALL WORK with both sources:
balance_sheet = finance.balance_sheet(period='year', lang='en', dropna=True)
income_stmt = finance.income_statement(period='quarter', lang='vi', dropna=True)
cash_flow = finance.cash_flow(period='year', dropna=True)
ratios = finance.ratio(period='quarter', lang='en', dropna=True)
```

**Parameters**:
- `period`: `'year'` | `'quarter'`
- `lang`: `'en'` | `'vi'`
- `dropna`: `True` | `False` (recommended: `True`)

**Performance**: Both sources similar speed (~300-800ms)

### 5. Trading APIs

```python
from vnstock import Trading

# ✅ VCI: Full support
trading = Trading(source='VCI')
price_board = trading.price_board(['VCB', 'ACB', 'FPT'])

# ⚠️ TCBS: Limited support
trading = Trading(source='TCBS')
# Some functions may not work
```

### 6. Screener APIs (TCBS Only)

```python
from vnstock import Screener
screener = Screener(source='TCBS')  # Only TCBS supported

# ✅ WORKS: Stock screening
results = screener.stock(
    params={"exchangeName": "HOSE,HNX,UPCOM"},
    limit=1000
)
```

### 7. Miscellaneous APIs

```python
from vnstock.explorer.misc import vcb_exchange_rate, sjc_gold_price, btmc_goldprice

# ✅ WORKS: Exchange rates
rates = vcb_exchange_rate(date='2024-12-15')

# ✅ WORKS: Gold prices
sjc_price = sjc_gold_price()
btmc_price = btmc_goldprice()
```

### 8. FX APIs (MSN Only)

```python
from vnstock import Vnstock

# ✅ WORKS: Foreign exchange data
fx = Vnstock().fx(symbol='JPYVND', source='MSN')
fx_data = fx.quote.history(start='2024-01-01', end='2024-12-31', interval='1D')

# Supported FX pairs: JPYVND, USDVND, EURVND
```

---

## 🛠️ Production Best Practices

### 1. Rate Limit Handling
```python
import time
from tenacity import RetryError

def safe_api_call(func, *args, **kwargs):
    try:
        time.sleep(2)  # 2-second delay between calls
        return func(*args, **kwargs)
    except RetryError:
        time.sleep(48)  # Wait for rate limit reset
        return func(*args, **kwargs)
```

### 2. Source Selection Strategy
```python
def get_stock_data(symbol, data_type='history'):
    if data_type in ['intraday', 'price_depth']:
        return Vnstock().stock(symbol=symbol, source='VCI')
    elif data_type == 'company_full':
        return Vnstock().stock(symbol=symbol, source='VCI')  # Full features
    else:
        return Vnstock().stock(symbol=symbol, source='TCBS')  # Faster for basic data
```

### 3. Error Handling
```python
def robust_data_fetch(symbol, start_date, end_date):
    sources = ['TCBS', 'VCI']  # Try TCBS first (faster)

    for source in sources:
        try:
            stock = Vnstock().stock(symbol=symbol, source=source)
            return stock.quote.history(start=start_date, end=end_date)
        except RetryError:
            continue

    raise Exception(f"All sources failed for {symbol}")
```

### 4. Data Validation
```python
def validate_response(df, symbol):
    if df is None or len(df) == 0:
        raise ValueError(f"No data returned for {symbol}")

    # Check for required columns
    required_cols = ['open', 'high', 'low', 'close', 'volume']
    missing_cols = [col for col in required_cols if col not in df.columns]
    if missing_cols:
        raise ValueError(f"Missing columns: {missing_cols}")

    return True
```

---

## 📋 Common Issues & Solutions

### Issue 1: Vietnamese Warning Messages
**Problem**: "Không phải là mã chứng khoán" warnings appear
**Solution**: These are just warnings, data usually still returns successfully

### Issue 2: RetryError on Valid Symbols
**Problem**: Some valid bonds/futures throw RetryError
**Solution**: Implement fallback logic, some symbols simply don't work

### Issue 3: Inconsistent Column Names
**Problem**: Same data from different sources may have different column names
**Solution**: Standardize column names post-processing

### Issue 4: Rate Limits
**Problem**: "Bạn đã gửi quá nhiều request" after sustained testing
**Solution**: Implement request throttling (2-3 seconds between calls)

---

## 🗄️ Database Integration

All API responses have been analyzed and SQL schemas generated. See:
- `api-schemas.sql` - Complete DDL statements
- `api-schemas.md` - Schema documentation
- `/output/raw_response/` - Raw CSV/JSON responses for reference

**Key Tables Generated**:
- `history_*` - Stock/index historical prices
- `company_*` - Company information tables
- `finance_*` - Financial statement tables
- `listing_*` - Market listing data

Each table includes proper data types, nullability, and sample data comments.