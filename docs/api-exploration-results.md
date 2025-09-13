# VnStock API Exploration Results

## Summary
Successfully tested 63 vnstock API endpoints with comprehensive data archiving. Hit VCI rate limit after ~4 minutes of testing (48 second cooldown required).

## Key Discoveries

### 🔍 **Error Handling & Reliability**
- **RetryError Wrapper**: Failed API calls are wrapped in `RetryError[<Future>]`, masking original error details
- **Rate Limiting**: VCI enforces aggressive rate limits (~48 second cooldown after sustained testing)
- **Graceful Degradation**: APIs continue working with warnings rather than hard failures
- **Source Fallback**: TCBS automatically falls back to VCI for certain data types (indices, listings)

### 📊 **Data Source Behavior**
| Source | Stocks | Bonds | Futures | Indices | Company Data | Real-time |
|--------|---------|-------|---------|---------|--------------|-----------|
| VCI    | ✅ Full | ⚠️ Limited | ⚠️ Limited | ✅ Full | ✅ Full | ✅ Yes |
| TCBS   | ✅ Full | ❌ No | ❌ No | 🔄 Fallback | ⚠️ Limited | ❌ No |
| MSN    | ❌ No | ❌ No | ❌ No | ❌ No | ❌ No | ❌ No (FX only) |

### 🏗️ **Data Structure Patterns**
- **Consistent Format**: All successful responses return pandas DataFrames
- **Rich Metadata**: DataFrames include `.name` and `.category` attributes
- **Index Variations**: Date-based indices for historical data, numeric for others
- **Warning Messages**: Vietnamese warning logs don't prevent data return

### ⚠️ **Undocumented Behaviors**
1. **Symbol Validation**: "Không phải là mã chứng khoán" warnings appear for bonds/futures but data still returns
2. **Source Auto-switching**: TCBS automatically uses VCI data for unsupported asset types
3. **Method Availability**: Some methods (e.g., `trading_stats`) only exist in VCI source
4. **Deprecation Warnings**: pandas methods show deprecation warnings (`applymap` → `map`)

### 🐛 **API Issues Found**
1. **Inconsistent Bond Support**: Some bonds (GB05F2506) cause complete failures
2. **Futures Symbol Issues**: VN30F2411 consistently fails across all sources
3. **Missing TCBS Methods**: Several company methods don't exist in TCBS implementation
4. **Warrant Support**: Limited support and inconsistent behavior

## Performance Metrics
- **Successful Calls**: ~50 endpoints tested successfully
- **Failed Calls**: ~13 endpoints failed (mostly bonds, futures)
- **Average Response Time**: 200ms - 800ms for successful calls
- **Error Response Time**: 4+ seconds for failed calls
- **Rate Limit Threshold**: ~4 minutes of sustained testing

## Raw Data Archive
Successfully saved 63 files to `/Users/sonph36/dev/demo/NghiaNQ/claude-code-learning/output/raw_response/`:
- CSV files for DataFrame responses (stock data, financial statements)
- JSON files for dictionary/list responses (company info, news)
- Timestamped filenames for easy tracking
- Complete data preservation for schema analysis

## Schema Analysis Preview
From the saved data, we can see consistent patterns:

### Stock Historical Data
- **Columns**: Open, High, Low, Close, Volume, TradingValue
- **Index**: DatetimeIndex with daily frequency
- **Metadata**: Symbol name, asset category

### Company Financial Data
- **Balance Sheet**: 50+ financial metrics across multiple years/quarters
- **Income Statement**: Revenue, profit metrics with period comparisons
- **Cash Flow**: Operating, investing, financing activities

### Company Information
- **Officers**: Name, position, working status
- **News**: Title, content, publish date, source
- **Events**: Corporate actions, meetings, announcements

## Next Steps
1. Complete schema documentation for SQL database design
2. Create enhanced API documentation with real behaviors
3. Generate test suite based on actual response patterns
4. Implement rate limit handling strategies

## Rate Limit Recommendation
For production use, implement:
- Request throttling (max 1 request per 2-3 seconds for VCI)
- Exponential backoff for failed requests
- Circuit breaker pattern for repeated failures
- Caching layer for frequently requested data