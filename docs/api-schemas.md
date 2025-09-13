# VnStock API Database Schemas

## Summary
- **CSV Files Analyzed**: 63
- **JSON Files Analyzed**: 0
- **Unique Table Types**: 32
- **Total Columns**: 783

## Table Types Discovered
- `all_symbols_20250913`
- `company_affiliate_vci`
- `company_events_vci`
- `company_news_vci`
- `company_officers_all`
- `company_officers_working`
- `company_overview_vci`
- `company_ratio_summary`
- `company_shareholders_vci`
- `company_subsidiaries_vci`
- `company_trading_stats`
- `finance_balance_sheet`
- `finance_cash_flow`
- `finance_income_statement`
- `finance_ratio_vci`
- `history_tcbs_futures`
- `history_tcbs_indices`
- `history_tcbs_stocks`
- `history_tcbs_warrants`
- `history_vci_bonds`
- `history_vci_futures`
- `history_vci_indices`
- `history_vci_stocks`
- `history_vci_warrants`
- `industries_icb_20250913`
- `intraday_tcbs_acb`
- `intraday_tcbs_vcb`
- `intraday_vci_acb`
- `intraday_vci_vcb`
- `price_depth_vci`
- `symbols_by_exchange`
- `symbols_by_industries`

## SQL DDL
```sql
-- VnStock API Database Schema
-- Generated from actual API responses

-- Table: company_shareholders_vci
-- Source: /Users/sonph36/dev/demo/NghiaNQ/claude-code-learning/output/raw_response/company_shareholders_VCI_VCB_20250913_105507_514662.csv
-- Rows: 47
CREATE TABLE company_shareholders_vci (
    id BIGINT NOT NULL,
    share_holder VARCHAR(100) NOT NULL,
    quantity BIGINT NOT NULL,
    share_own_percent DECIMAL(15,4) NOT NULL,
    update_date VARCHAR(20) NOT NULL
);

-- Sample data for company_shareholders_vci:
-- id: [88249277, 88249223, 88261662]
-- share_holder: ['Ngân Hàng Nhà Nước Việt Nam', 'Mizuho Bank Limited', 'Quỹ Đầu tư Chính phủ Singapore (GIC)']
-- quantity: [6250338579, 1253366534, 84503639]
-- share_own_percent: [0.748, 0.15, 0.0101]
-- update_date: ['2025-08-11', '2025-08-11', '2025-08-11']


-- Table: symbols_by_industries
-- Source: /Users/sonph36/dev/demo/NghiaNQ/claude-code-learning/output/raw_response/symbols_by_industries_20250913_105406_000969.csv
-- Rows: 1583
CREATE TABLE symbols_by_industries (
    symbol VARCHAR(20) NOT NULL,
    organ_name VARCHAR(500) NOT NULL,
    icb_name3 VARCHAR(100) NOT NULL,
    icb_name2 VARCHAR(100) NOT NULL,
    icb_name4 VARCHAR(100) NOT NULL,
    com_type_code VARCHAR(20) NOT NULL,
    icb_code1 BIGINT NOT NULL,
    icb_code2 BIGINT NOT NULL,
    icb_code3 BIGINT NOT NULL,
    icb_code4 BIGINT NOT NULL
);

-- Sample data for symbols_by_industries:
-- symbol: ['F88', 'DVT', 'AGR']
-- organ_name: ['Công ty Cổ phần Đầu tư F88', 'Trung tâm Đào tạo nghiệp vụ Giao thông vận tải Bình Định', 'Công ty Cổ phần Chứng khoán AGRIBANK']
-- icb_name3: ['Dịch vụ tài chính', 'Tư vấn & Hỗ trợ Kinh doanh', 'Dịch vụ tài chính']
-- icb_name2: ['Dịch vụ tài chính', 'Hàng & Dịch vụ Công nghiệp', 'Dịch vụ tài chính']
-- icb_name4: ['Tài chính cá nhân', 'Đào tạo & Việc làm', 'Môi giới chứng khoán']
-- com_type_code: ['CT', 'CT', 'CK']
-- icb_code1: [8000, 2000, 8000]
-- icb_code2: [8700, 2700, 8700]
-- icb_code3: [8770, 2790, 8770]
-- icb_code4: [8773, 2793, 8777]


-- Table: company_events_vci
-- Source: /Users/sonph36/dev/demo/NghiaNQ/claude-code-learning/output/raw_response/company_events_VCI_FPT_20250913_105507_750313.csv
-- Rows: 80
CREATE TABLE company_events_vci (
    id BIGINT NOT NULL,
    event_title VARCHAR(500) NOT NULL,
    en__event_title VARCHAR(500) NULL,
    public_date VARCHAR(20) NOT NULL,
    issue_date VARCHAR(20) NOT NULL,
    source_url VARCHAR(500) NULL,
    event_list_code VARCHAR(20) NOT NULL,
    ratio DECIMAL(15,4) NULL,
    value DECIMAL(15,4) NULL,
    record_date VARCHAR(20) NOT NULL,
    exright_date VARCHAR(20) NOT NULL,
    event_list_name VARCHAR(100) NOT NULL,
    en__event_list_name VARCHAR(100) NOT NULL
);

-- Sample data for company_events_vci:
-- id: [23381, 23361, 23383]
-- event_title: ['FPT-Trả cổ tức còn lại năm 2015 bằng tiền 1.000VND/cổ phiếu', 'Niêm yết thêm', 'FPT-Tạm ứng cổ tức đợt 1 năm 2016 bằng tiền 1.000VND/CP']
-- en__event_title: ['FPT-Pays 2nd 2015 cash dividend at VND1,000/share', 'FPT-Pays 1st 2016 interim cash dividend at VND1,000/share', 'FPT- Lists additional 100,718,556 shares']
-- public_date: ['2016-05-19', '2011-09-28', '2016-08-05']
-- issue_date: ['2016-06-10', '2011-10-06', '2016-09-07']
-- source_url: ['http://fiinpro.com/News/Detail/293995?lang=vi-VN', 'http://fiinpro.com/News/Detail/303440?lang=vi-VN', 'http://fiinpro.com/News/Detail/5205928?lang=vi-VN']
-- event_list_code: ['DIV', 'AIS', 'DIV']
-- ratio: [0.0, 0.15, 0.1]
-- value: [0.0, 1500.0, 1000.0]
-- record_date: ['2016-05-30', '1753-01-01', '2016-08-23']
-- exright_date: ['2016-05-27', '1753-01-01', '2016-08-22']
-- event_list_name: ['Trả cổ tức bằng tiền mặt', 'Niêm yết thêm', 'Trả cổ tức bằng tiền mặt']
-- en__event_list_name: ['Cash Dividend', 'Additional Listing', 'Cash Dividend']


-- Table: company_overview_vci
-- Source: /Users/sonph36/dev/demo/NghiaNQ/claude-code-learning/output/raw_response/company_overview_VCI_VCB_20250913_105507_512942.csv
-- Rows: 1
CREATE TABLE company_overview_vci (
    symbol VARCHAR(20) NOT NULL,
    id BIGINT NOT NULL,
    issue_share BIGINT NOT NULL,
    history TEXT NOT NULL,
    company_profile TEXT NOT NULL,
    icb_name3 VARCHAR(20) NOT NULL,
    icb_name2 VARCHAR(20) NOT NULL,
    icb_name4 VARCHAR(20) NOT NULL,
    financial_ratio_issue_share BIGINT NOT NULL,
    charter_capital BIGINT NOT NULL
);

-- Sample data for company_overview_vci:
-- symbol: ['VCB']
-- id: [75836]
-- issue_share: [8355675094]
-- history: [' - Ngày 30/10/1962: Ngân hàng Ngoại thương Việt Nam (Vietcombank) được thành lập có tiền thân là Cục Ngoại Hối trực thuộc Ngân Hàng Quốc Gia Việt Nam;  - Ngày 01/04/1963: Vietcombank chính thức đi vào hoạt động;  - Năm 1990: Vietcombank chuyển thành một NHTM nhà nước hoạt động đa năng;  - Năm 2007: Vietcombank và NHTMCP SeaBank ký kết Hợp đồng với đối tác Cardif thành lập Công ty TNHH Bảo hiểm Nhân thọ Vietcombank – Cardif (VCLI);  - Ngày 26/12/2007: Vietcombank phát hành đợt cổ phiếu đầu tiên ra công chúng.  - Năm 2008: Ngân hàng ngoại thương Việt Nam chính thức chuyển đổi thành Ngân Hàng TMCP Ngoại Thương Việt Nam;  - Năm 2009: Cổ phiếu của Vietcombank chính thức được niêm yết trên Sở Giao dịch Chứng khoán Thành phố Hồ Chí Minh (HOSE);  - Ngày 30/09/2011: Ngân hàng Mizuho (MHCB) đã chính thức trở thành nhà đầu tư chiến lược vào Vietcombank, nắm giữ 15% vốn điều lệ của Vietcombank;  - Ngày 16/01/2019: Tăng vốn điều lệ lên 37.088.774.480.000 đồng;  - Ngày 10/03/2022: Tăng vốn điều lệ lên 47.325.165.710.000 đồng;  - Ngày 05/10/2023: Tăng vốn điều lệ lên 55.890.912.620.000 đồng;  - Ngày 28/04/2025: Tăng vốn điều lệ lên 83.556.750.940.000 đồng do phát hành cổ phiếu trả cổ tức;']
-- company_profile: ['Ngân hàng Thương mại Cổ phần Ngoại thương Việt Nam (Vietcombank) chính thức đi vào hoạt động ngày 01/04/1963. Là ngân hàng thương mại nhà nước đầu tiên được Chính phủ lựa chọn thực hiện thí điểm cổ phần hoá, Ngân hàng Ngoại thương Việt Nam chính thức hoạt động với tư cách là một Ngân hàng Thương mại Cổ phần từ ngày 02/06/2008 sau khi thực hiện thành công kế hoạch cổ phần hóa thông qua việc phát hành cổ phiếu lần đầu ra công chúng. Năm 2024, so với cùng kỳ, biên lãi thuần (NIM) ở mức 2.86%, giảm 0.15%. Tỷ lệ nợ xấu ở mức 0.96%, giảm 0.02%. Tỷ lệ bao phủ nợ xấu ở mức 223.31%, giảm 6.99%. Lợi nhuận sau thuế công ty mẹ có giá trị bằng 33,8 nghìn tỷ đồng, tăng 2.42%. Tỷ suất lợi nhuận trên vốn chủ sở hữu (ROE) ở mức 18.74%, giảm 3.25%. VCB chính thức niêm yết và giao dịch trên Sở Giao dịch Chứng khoán Thành phố Hồ Chí Minh từ năm 2009.']
-- icb_name3: ['Ngân hàng']
-- icb_name2: ['Ngân hàng']
-- icb_name4: ['Ngân hàng']
-- financial_ratio_issue_share: [8355675094]
-- charter_capital: [83556750940000]


-- Table: industries_icb_20250913
-- Source: /Users/sonph36/dev/demo/NghiaNQ/claude-code-learning/output/raw_response/industries_icb_20250913_105406_187712.csv
-- Rows: 155
CREATE TABLE industries_icb_20250913 (
    icb_name VARCHAR(100) NOT NULL,
    en_icb_name VARCHAR(100) NOT NULL,
    icb_code BIGINT NOT NULL,
    level BIGINT NOT NULL
);

-- Sample data for industries_icb_20250913:
-- icb_name: ['Sản xuất Dầu khí', 'Thiết bị, Dịch vụ và Phân phối Dầu khí', 'Hóa chất']
-- en_icb_name: ['Oil & Gas Producers', 'Oil Equipment, Services & Distribution', 'Chemicals']
-- icb_code: [530, 570, 1350]
-- level: [3, 3, 3]


-- Table: history_vci_stocks
-- Source: /Users/sonph36/dev/demo/NghiaNQ/claude-code-learning/output/raw_response/history_VCI_stocks_ACB_1W_20250913_105408_691343.csv
-- Rows: 5
CREATE TABLE history_vci_stocks (
    time VARCHAR(20) NOT NULL,
    open DECIMAL(15,4) NOT NULL,
    high DECIMAL(15,4) NOT NULL,
    low DECIMAL(15,4) NOT NULL,
    close DECIMAL(15,4) NOT NULL,
    volume BIGINT NOT NULL
);

-- Sample data for history_vci_stocks:
-- time: ['2024-12-08', '2024-12-15', '2024-12-22']
-- open: [21.1, 21.39, 21.01]
-- high: [21.51, 21.43, 21.1]
-- low: [20.76, 20.97, 20.64]
-- close: [21.43, 21.01, 20.72]
-- volume: [27568439, 29566615, 26332730]


-- Table: company_trading_stats
-- Source: /Users/sonph36/dev/demo/NghiaNQ/claude-code-learning/output/raw_response/company_trading_stats_VCI_VCB_20250913_105507_525373.csv
-- Rows: 1
CREATE TABLE company_trading_stats (
    symbol VARCHAR(20) NOT NULL,
    exchange VARCHAR(20) NOT NULL,
    ev BIGINT NOT NULL,
    ceiling BIGINT NOT NULL,
    floor BIGINT NOT NULL,
    ref_price BIGINT NOT NULL,
    open BIGINT NOT NULL,
    match_price BIGINT NOT NULL,
    close_price BIGINT NOT NULL,
    price_change BIGINT NOT NULL,
    price_change_pct DECIMAL(15,4) NOT NULL,
    high BIGINT NOT NULL,
    low BIGINT NOT NULL,
    total_volume BIGINT NOT NULL,
    high_price_1y BIGINT NOT NULL,
    low_price_1y BIGINT NOT NULL,
    pct_low_change_1y DECIMAL(15,4) NOT NULL,
    pct_high_change_1y DECIMAL(15,4) NOT NULL,
    foreign_volume BIGINT NOT NULL,
    foreign_room BIGINT NOT NULL,
    avg_match_volume_2w BIGINT NOT NULL,
    foreign_holding_room BIGINT NOT NULL,
    current_holding_ratio DECIMAL(15,4) NOT NULL,
    max_holding_ratio DECIMAL(15,4) NOT NULL
);

-- Sample data for company_trading_stats:
-- symbol: ['VCB']
-- exchange: ['HOSE']
-- ev: [367762207540000]
-- ceiling: [70200]
-- floor: [61200]
-- ref_price: [65700]
-- open: [66200]
-- match_price: [65800]
-- close_price: [65800]
-- price_change: [100]
-- price_change_pct: [0.00152207]
-- high: [66200]
-- low: [65000]
-- total_volume: [5700154]
-- high_price_1y: [70600]
-- low_price_1y: [52000]
-- pct_low_change_1y: [0.2533333333]
-- pct_high_change_1y: [-0.0477568741]
-- foreign_volume: [2647999]
-- foreign_room: [2506702528]
-- avg_match_volume_2w: [8598689]
-- foreign_holding_room: [1813871378]
-- current_holding_ratio: [0.2170825645557347]
-- max_holding_ratio: [0.3]


-- Table: finance_income_statement
-- Source: /Users/sonph36/dev/demo/NghiaNQ/claude-code-learning/output/raw_response/finance_income_statement_VCI_VCB_quarter_vi_20250913_105511_412977.csv
-- Rows: 50
CREATE TABLE finance_income_statement (
    cp VARCHAR(20) NOT NULL,
    năm BIGINT NOT NULL,
    kỳ BIGINT NOT NULL,
    doanh thu (đồng) BIGINT NOT NULL,
    tăng trưởng doanh thu (%) DECIMAL(15,4) NOT NULL,
    lợi nhuận sau thuế của cổ đông công ty mẹ (đồng) BIGINT NOT NULL,
    tăng trưởng lợi nhuận (%) DECIMAL(15,4) NOT NULL,
    thu nhập lãi và các khoản tương tự BIGINT NOT NULL,
    chi phí lãi và các khoản tương tự BIGINT NOT NULL,
    thu nhập lãi thuần BIGINT NOT NULL,
    thu nhập từ hoạt động dịch vụ BIGINT NOT NULL,
    chi phí hoạt động dịch vụ BIGINT NOT NULL,
    lãi thuần từ hoạt động dịch vụ BIGINT NOT NULL,
    kinh doanh ngoại hối và vàng BIGINT NOT NULL,
    chứng khoán kinh doanh BIGINT NOT NULL,
    chứng khoán đầu tư BIGINT NOT NULL,
    hoạt động khác BIGINT NOT NULL,
    chi phí hoạt động khác BIGINT NOT NULL,
    lãi/lỗ thuần từ hoạt động khác BIGINT NOT NULL,
    cố tức đã nhận BIGINT NOT NULL,
    tổng thu nhập hoạt động BIGINT NOT NULL,
    chi phí quản lý dn BIGINT NOT NULL,
    ln từ hđkd trước cf dự phòng BIGINT NOT NULL,
    chi phí dự phòng rủi ro tín dụng BIGINT NOT NULL,
    ln trước thuế BIGINT NOT NULL,
    thuế tndn BIGINT NOT NULL,
    chi phí thuế tndn hiện hành BIGINT NOT NULL,
    chi phí thuế tndn hoãn lại BIGINT NOT NULL,
    cổ đông thiểu số BIGINT NOT NULL,
    lợi nhuận thuần BIGINT NOT NULL,
    cổ đông của công ty mẹ BIGINT NOT NULL,
    lãi cơ bản trên cổ phiếu BIGINT NOT NULL
);

-- Sample data for finance_income_statement:
-- cp: ['VCB', 'VCB', 'VCB']
-- năm: [2025, 2025, 2024]
-- kỳ: [2, 1, 4]
-- doanh thu (đồng): [25217499000000, 24574904000000, 23581262000000]
-- tăng trưởng doanh thu (%): [0.1029970772927282, 0.0231162306210828, -0.0604247999355799]
-- lợi nhuận sau thuế của cổ đông công ty mẹ (đồng): [8831885000000, 8696229000000, 8565378000000]
-- tăng trưởng lợi nhuận (%): [0.0877490666198324, 0.0135469760125762, -0.0844089583503028]
-- thu nhập lãi và các khoản tương tự: [25217499000000, 24574904000000, 23581262000000]
-- chi phí lãi và các khoản tương tự: [-11057307000000, -10887751000000, -9738930000000]
-- thu nhập lãi thuần: [14160192000000, 13687153000000, 13842332000000]
-- thu nhập từ hoạt động dịch vụ: [2810503000000, 2727520000000, 3368816000000]
-- chi phí hoạt động dịch vụ: [-1949559000000, -1921556000000, -2445033000000]
-- lãi thuần từ hoạt động dịch vụ: [860944000000, 805964000000, 923783000000]
-- kinh doanh ngoại hối và vàng: [1635290000000, 2023940000000, 1586183000000]
-- chứng khoán kinh doanh: [-2625000000, 36488000000, 4472000000]
-- chứng khoán đầu tư: [3616000000, 0, 2735000000]
-- hoạt động khác: [1415156000000, 1017049000000, 1833975000000]
-- chi phí hoạt động khác: [-262228000000, -354171000000, -549322000000]
-- lãi/lỗ thuần từ hoạt động khác: [1152928000000, 662878000000, 1284653000000]
-- cố tức đã nhận: [57892000000, 48303000000, 66378000000]
-- tổng thu nhập hoạt động: [17868237000000, 17264726000000, 17710536000000]
-- chi phí quản lý dn: [-6024732000000, -5652437000000, -7040188000000]
-- ln từ hđkd trước cf dự phòng: [11843505000000, 11612289000000, 10670348000000]
-- chi phí dự phòng rủi ro tín dụng: [-809590000000, -752356000000, 32329000000]
-- ln trước thuế: [11033915000000, 10859933000000, 10702677000000]
-- thuế tndn: [-2196544000000, -2158207000000, -2132756000000]
-- chi phí thuế tndn hiện hành: [-2198412000000, -2158599000000, -2274403000000]
-- chi phí thuế tndn hoãn lại: [1868000000, 392000000, 141647000000]
-- cổ đông thiểu số: [-5486000000, -5497000000, -4543000000]
-- lợi nhuận thuần: [8837371000000, 8701726000000, 8569921000000]
-- cổ đông của công ty mẹ: [8831885000000, 8696229000000, 8565378000000]
-- lãi cơ bản trên cổ phiếu: [1057, 1041, 1050]


-- Table: history_tcbs_stocks
-- Source: /Users/sonph36/dev/demo/NghiaNQ/claude-code-learning/output/raw_response/history_TCBS_stocks_ACB_1W_20250913_105433_480505.csv
-- Rows: 250
CREATE TABLE history_tcbs_stocks (
    time VARCHAR(20) NOT NULL,
    open DECIMAL(15,4) NOT NULL,
    high DECIMAL(15,4) NOT NULL,
    low DECIMAL(15,4) NOT NULL,
    close DECIMAL(15,4) NOT NULL,
    volume BIGINT NOT NULL
);

-- Sample data for history_tcbs_stocks:
-- time: ['2020-03-16', '2020-03-23', '2020-03-30']
-- open: [6.35, 6.12, 5.63]
-- high: [6.7, 6.18, 5.63]
-- low: [5.8, 5.51, 4.65]
-- close: [6.18, 5.68, 5.51]
-- volume: [23552487, 26067462, 16792762]


-- Table: history_vci_warrants
-- Source: /Users/sonph36/dev/demo/NghiaNQ/claude-code-learning/output/raw_response/history_VCI_warrants_CFPT2314_1D_20250913_105427_152372.csv
-- Rows: 22
CREATE TABLE history_vci_warrants (
    time VARCHAR(20) NOT NULL,
    open DECIMAL(15,4) NOT NULL,
    high DECIMAL(15,4) NOT NULL,
    low DECIMAL(15,4) NOT NULL,
    close DECIMAL(15,4) NOT NULL,
    volume BIGINT NOT NULL
);

-- Sample data for history_vci_warrants:
-- time: ['2024-12-02', '2024-12-03', '2024-12-04']
-- open: [6.84, 6.71, 6.9]
-- high: [7.1, 7.11, 7.15]
-- low: [6.61, 6.67, 6.78]
-- close: [6.68, 6.95, 6.98]
-- volume: [468200, 101300, 208700]


-- Table: finance_balance_sheet
-- Source: /Users/sonph36/dev/demo/NghiaNQ/claude-code-learning/output/raw_response/finance_balance_sheet_VCI_VCB_quarter_vi_20250913_105510_997033.csv
-- Rows: 50
CREATE TABLE finance_balance_sheet (
    cp VARCHAR(20) NOT NULL,
    năm BIGINT NOT NULL,
    kỳ BIGINT NOT NULL,
    tổng cộng tài sản (đồng) BIGINT NOT NULL,
    tiền và tương đương tiền (đồng) BIGINT NOT NULL,
    tiền gửi tại ngân hàng nhà nước việt nam BIGINT NOT NULL,
    tiền gửi tại các tctd khác và cho vay các tctd khác BIGINT NOT NULL,
    chứng khoán kinh doanh BIGINT NOT NULL,
    _chứng khoán kinh doanh BIGINT NOT NULL,
    dự phòng giảm giá chứng khoán kinh doanh BIGINT NOT NULL,
    các công cụ tài chính phái sinh và khoản nợ tài chính khác BIGINT NOT NULL,
    cho vay khách hàng BIGINT NOT NULL,
    _cho vay khách hàng BIGINT NOT NULL,
    dự phòng rủi ro cho vay khách hàng BIGINT NOT NULL,
    chứng khoán đầu tư BIGINT NOT NULL,
    chứng khoán đầu tư sẵn sàng để bán BIGINT NOT NULL,
    chứng khoán đầu tư giữ đến ngày đáo hạn BIGINT NOT NULL,
    dự phòng giảm giá chứng khoán đầu tư BIGINT NOT NULL,
    đầu tư dài hạn (đồng) BIGINT NOT NULL,
    đầu tư vào công ty con BIGINT NOT NULL,
    đầu tư vào công ty liên doanh BIGINT NOT NULL,
    tài sản dài hạn khác (đồng) BIGINT NOT NULL,
    dự phòng giảm giá đầu tư dài hạn BIGINT NOT NULL,
    tài sản cố định (đồng) BIGINT NOT NULL,
    tài sản cố định hữu hình BIGINT NOT NULL,
    tài sản cố định vô hình BIGINT NOT NULL,
    tài sản có khác BIGINT NOT NULL,
    tổng cộng nguồn vốn (đồng) BIGINT NOT NULL,
    nợ phải trả (đồng) BIGINT NOT NULL,
    các khoản nợ chính phủ và nhnn việt nam BIGINT NOT NULL,
    tiền gửi và vay các tổ chức tín dụng khác BIGINT NOT NULL,
    tiền gửi của khách hàng BIGINT NOT NULL,
    _các công cụ tài chính phái sinh và khoản nợ tài chính khác BIGINT NOT NULL,
    vốn tài trợ, uỷ thác đầu tư của cp và các tổ chức td khác BIGINT NOT NULL,
    phát hành giấy tờ có giá BIGINT NOT NULL,
    các khoản nợ khác BIGINT NOT NULL,
    vốn chủ sở hữu (đồng) BIGINT NOT NULL,
    vốn của tổ chức tín dụng BIGINT NOT NULL,
    quỹ của tổ chức tín dụng BIGINT NOT NULL,
    chênh lệch tỷ giá hối đoái BIGINT NOT NULL,
    chênh lệch đánh giá lại tài sản BIGINT NOT NULL,
    lãi chưa phân phối (đồng) BIGINT NOT NULL,
    cổ đông thiểu số BIGINT NOT NULL,
    vốn góp của chủ sở hữu (đồng) BIGINT NOT NULL,
    các quỹ khác BIGINT NOT NULL,
    lợi ích của cổ đông thiểu số BIGINT NOT NULL
);

-- Sample data for finance_balance_sheet:
-- cp: ['VCB', 'VCB', 'VCB']
-- năm: [2025, 2025, 2024]
-- kỳ: [2, 1, 4]
-- tổng cộng tài sản (đồng): [2217636600000000, 2109260616000000, 2085873522000000]
-- tiền và tương đương tiền (đồng): [14790170000000, 13713225000000, 14268064000000]
-- tiền gửi tại ngân hàng nhà nước việt nam: [37686004000000, 28020997000000, 49340493000000]
-- tiền gửi tại các tctd khác và cho vay các tctd khác: [432541459000000, 410587576000000, 389951898000000]
-- chứng khoán kinh doanh: [7992828000000, 8417843000000, 4876237000000]
-- _chứng khoán kinh doanh: [8031786000000, 8448472000000, 4908527000000]
-- dự phòng giảm giá chứng khoán kinh doanh: [-38958000000, -30629000000, -32290000000]
-- các công cụ tài chính phái sinh và khoản nợ tài chính khác: [0, 0, 1314434000000]
-- cho vay khách hàng: [1522462472000000, 1433896493000000, 1418015724000000]
-- _cho vay khách hàng: [1555769476000000, 1466390536000000, 1449198899000000]
-- dự phòng rủi ro cho vay khách hàng: [-33307004000000, -32494043000000, -31183175000000]
-- chứng khoán đầu tư: [162434366000000, 176979243000000, 167383349000000]
-- chứng khoán đầu tư sẵn sàng để bán: [128742046000000, 108816448000000, 86799901000000]
-- chứng khoán đầu tư giữ đến ngày đáo hạn: [33936124000000, 68407949000000, 80829540000000]
-- dự phòng giảm giá chứng khoán đầu tư: [-243804000000, -245154000000, -246092000000]
-- đầu tư dài hạn (đồng): [2314396000000, 2268608000000, 2228098000000]
-- đầu tư vào công ty con: [0, 0, 0]
-- đầu tư vào công ty liên doanh: [860474000000, 814686000000, 774176000000]
-- tài sản dài hạn khác (đồng): [1528922000000, 1528922000000, 1528922000000]
-- dự phòng giảm giá đầu tư dài hạn: [-75000000000, -75000000000, -75000000000]
-- tài sản cố định (đồng): [7967792000000, 8015849000000, 8092877000000]
-- tài sản cố định hữu hình: [5487426000000, 5494709000000, 5530579000000]
-- tài sản cố định vô hình: [2480366000000, 2521140000000, 2562298000000]
-- tài sản có khác: [29447113000000, 27360782000000, 30402348000000]
-- tổng cộng nguồn vốn (đồng): [2217636600000000, 2109260616000000, 2085873522000000]
-- nợ phải trả (đồng): [2003887178000000, 1904318782000000, 1889664354000000]
-- các khoản nợ chính phủ và nhnn việt nam: [99737152000000, 125298467000000, 78237337000000]
-- tiền gửi và vay các tổ chức tín dụng khác: [258784288000000, 222764271000000, 234533958000000]
-- tiền gửi của khách hàng: [1586682675000000, 1509113389000000, 1514664850000000]
-- _các công cụ tài chính phái sinh và khoản nợ tài chính khác: [47261000000, 306420000000, 0]
-- vốn tài trợ, uỷ thác đầu tư của cp và các tổ chức td khác: [2000000, 2000000, 529000000]
-- phát hành giấy tờ có giá: [24165140000000, 14165059000000, 24125059000000]
-- các khoản nợ khác: [34470660000000, 32671174000000, 38102621000000]
-- vốn chủ sở hữu (đồng): [213749422000000, 204941834000000, 196209168000000]
-- vốn của tổ chức tín dụng: [89361977000000, 89361977000000, 61696139000000]
-- quỹ của tổ chức tín dụng: [37060591000000, 37052974000000, 37052974000000]
-- chênh lệch tỷ giá hối đoái: [-926111000000, -951532000000, -968292000000]
-- chênh lệch đánh giá lại tài sản: [0, 0, 0]
-- lãi chưa phân phối (đồng): [88145614000000, 79376463000000, 98332086000000]
-- cổ đông thiểu số: [0, 0, 0]
-- vốn góp của chủ sở hữu (đồng): [83556751000000, 83556751000000, 55890913000000]
-- các quỹ khác: [809837000000, 809837000000, 809837000000]
-- lợi ích của cổ đông thiểu số: [107351000000, 101952000000, 96261000000]


-- Table: company_officers_all
-- Source: /Users/sonph36/dev/demo/NghiaNQ/claude-code-learning/output/raw_response/company_officers_all_VCI_FPT_20250913_105507_762110.csv
-- Rows: 52
CREATE TABLE company_officers_all (
    id BIGINT NOT NULL,
    officer_name VARCHAR(100) NOT NULL,
    officer_position VARCHAR(100) NOT NULL,
    position_short_name VARCHAR(100) NOT NULL,
    update_date VARCHAR(20) NOT NULL,
    officer_own_percent DECIMAL(15,4) NOT NULL,
    quantity BIGINT NOT NULL,
    type VARCHAR(100) NOT NULL
);

-- Sample data for company_officers_all:
-- id: [9, 10, 11]
-- officer_name: ['Trương Gia Bình', 'Bùi Quang Ngọc', 'Đỗ Cao Bảo']
-- officer_position: ['Chủ tịch Hội đồng Quản trị', 'Phó Chủ tịch Hội đồng Quản trị', 'Thành viên Hội đồng Quản trị']
-- position_short_name: ['Chủ tịch HĐQT', 'Phó Chủ tịch HĐQT', 'TV HĐQT']
-- update_date: ['2025-08-12', '2025-08-12', '2025-08-12']
-- officer_own_percent: [0.0689, 0.0148, 0.0093]
-- quantity: [102041710, 21961492, 13821131]
-- type: ['đang làm việc', 'đang làm việc', 'đang làm việc']


-- Table: intraday_tcbs_vcb
-- Source: /Users/sonph36/dev/demo/NghiaNQ/claude-code-learning/output/raw_response/intraday_TCBS_VCB_20250913_105428_944740.csv
-- Rows: 100
CREATE TABLE intraday_tcbs_vcb (
    time VARCHAR(100) NOT NULL,
    price DECIMAL(15,4) NOT NULL,
    volume BIGINT NOT NULL,
    match_type DECIMAL(15,4) NULL
);

-- Sample data for intraday_tcbs_vcb:
-- time: ['2025-09-12 14:45:00+07:00', '2025-09-12 14:45:00+07:00', '2025-09-12 14:45:00+07:00']
-- price: [65800.0, 65800.0, 65800.0]
-- volume: [500, 1000, 2100]


-- Table: history_tcbs_warrants
-- Source: /Users/sonph36/dev/demo/NghiaNQ/claude-code-learning/output/raw_response/history_TCBS_warrants_CFPT2314_1W_20250913_105506_839389.csv
-- Rows: 62
CREATE TABLE history_tcbs_warrants (
    time VARCHAR(20) NOT NULL,
    open DECIMAL(15,4) NOT NULL,
    high DECIMAL(15,4) NOT NULL,
    low DECIMAL(15,4) NOT NULL,
    close DECIMAL(15,4) NOT NULL,
    volume BIGINT NOT NULL
);

-- Sample data for history_tcbs_warrants:
-- time: ['2023-10-30', '2023-11-06', '2023-11-13']
-- open: [1.87, 1.88, 1.97]
-- high: [1.92, 2.07, 2.05]
-- low: [1.61, 1.85, 1.87]
-- close: [1.88, 1.98, 1.92]
-- volume: [292800, 394200, 464300]


-- Table: history_vci_futures
-- Source: /Users/sonph36/dev/demo/NghiaNQ/claude-code-learning/output/raw_response/history_VCI_futures_VN30F1M_1W_20250913_105418_113422.csv
-- Rows: 5
CREATE TABLE history_vci_futures (
    time VARCHAR(20) NOT NULL,
    open DECIMAL(15,4) NOT NULL,
    high DECIMAL(15,4) NOT NULL,
    low DECIMAL(15,4) NOT NULL,
    close DECIMAL(15,4) NOT NULL,
    volume BIGINT NOT NULL
);

-- Sample data for history_vci_futures:
-- time: ['2024-12-08', '2024-12-15', '2024-12-22']
-- open: [1322.6, 1342.0, 1333.0]
-- high: [1348.9, 1351.4, 1338.3]
-- low: [1302.2, 1330.1, 1309.8]
-- close: [1342.0, 1335.0, 1321.2]
-- volume: [1064249, 943862, 794079]


-- Table: finance_cash_flow
-- Source: /Users/sonph36/dev/demo/NghiaNQ/claude-code-learning/output/raw_response/finance_cash_flow_VCI_VCB_quarter_vi_20250913_105511_621827.csv
-- Rows: 50
CREATE TABLE finance_cash_flow (
    cp VARCHAR(20) NOT NULL,
    năm BIGINT NOT NULL,
    kỳ BIGINT NOT NULL,
    (lãi)/lỗ các hoạt động khác BIGINT NOT NULL,
    lưu chuyển tiền thuần từ hđkd trước thay đổi vlđ BIGINT NOT NULL,
    lưu chuyển tiền thuần từ hđkd trước thuế BIGINT NOT NULL,
    chi từ các quỹ của tctd BIGINT NOT NULL,
    mua sắm tscđ BIGINT NOT NULL,
    tiền thu cổ tức và lợi nhuận được chia BIGINT NOT NULL,
    lưu chuyển từ hoạt động đầu tư BIGINT NOT NULL,
    tăng vốn cổ phần từ góp vốn và/hoặc phát hành cổ phiếu BIGINT NOT NULL,
    lưu chuyển tiền từ hoạt động tài chính BIGINT NOT NULL,
    lưu chuyển tiền thuần trong kỳ BIGINT NOT NULL,
    tiền và tương đương tiền BIGINT NOT NULL,
    ảnh hưởng của chênh lệch tỷ giá BIGINT NOT NULL,
    tiền và tương đương tiền cuối kỳ BIGINT NOT NULL,
    lưu chuyển tiền tệ ròng từ các hoạt động sxkd BIGINT NOT NULL,
    tiền thu được từ thanh lý tài sản cố định BIGINT NOT NULL,
    đầu tư vào các doanh nghiệp khác BIGINT NOT NULL,
    tiền thu từ việc bán các khoản đầu tư vào doanh nghiệp khác BIGINT NOT NULL,
    cổ tức đã trả BIGINT NOT NULL
);

-- Sample data for finance_cash_flow:
-- cp: ['VCB', 'VCB', 'VCB']
-- năm: [2025, 2025, 2024]
-- kỳ: [2, 1, 4]
-- (lãi)/lỗ các hoạt động khác: [-57261000000, -98301000000, -343813000000]
-- lưu chuyển tiền thuần từ hđkd trước thay đổi vlđ: [9933187000000, 3115299000000, 10425121000000]
-- lưu chuyển tiền thuần từ hđkd trước thuế: [38500239000000, -12003988000000, 117759748000000]
-- chi từ các quỹ của tctd: [-582937000000, -1176607000000, -646942000000]
-- mua sắm tscđ: [-194907000000, -186147000000, -531176000000]
-- tiền thu cổ tức và lợi nhuận được chia: [12103000000, 9703000000, 24710000000]
-- lưu chuyển từ hoạt động đầu tư: [-179204000000, -174898000000, -501783000000]
-- tăng vốn cổ phần từ góp vốn và/hoặc phát hành cổ phiếu: [0, 0, 0]
-- lưu chuyển tiền từ hoạt động tài chính: [0, 0, -19963000000]
-- lưu chuyển tiền thuần trong kỳ: [37738098000000, -13355493000000, 116591060000000]
-- tiền và tương đương tiền: [417258692000000, 430614185000000, 314023125000000]
-- ảnh hưởng của chênh lệch tỷ giá: [0, 0, 0]
-- tiền và tương đương tiền cuối kỳ: [454996790000000, 417258692000000, 430614185000000]
-- lưu chuyển tiền tệ ròng từ các hoạt động sxkd: [37917302000000, -13180595000000, 117112806000000]
-- tiền thu được từ thanh lý tài sản cố định: [3754000000, 1678000000, 5492000000]
-- đầu tư vào các doanh nghiệp khác: [0, 0, 0]
-- tiền thu từ việc bán các khoản đầu tư vào doanh nghiệp khác: [0, 0, 0]
-- cổ tức đã trả: [0, 0, -19963000000]


-- Table: intraday_vci_vcb
-- Source: /Users/sonph36/dev/demo/NghiaNQ/claude-code-learning/output/raw_response/intraday_VCI_VCB_20250913_105407_759912.csv
-- Rows: 100
CREATE TABLE intraday_vci_vcb (
    time VARCHAR(100) NOT NULL,
    price DECIMAL(15,4) NOT NULL,
    volume BIGINT NOT NULL,
    match_type VARCHAR(20) NOT NULL,
    id BIGINT NOT NULL
);

-- Sample data for intraday_vci_vcb:
-- time: ['2025-09-12 14:45:00+07:00', '2025-09-12 14:45:00+07:00', '2025-09-12 14:45:00+07:00']
-- price: [65.8, 65.8, 65.8]
-- volume: [2100, 6300, 100]
-- match_type: ['Buy', 'Buy', 'Buy']
-- id: [364182486, 364182409, 364182410]


-- Table: company_subsidiaries_vci
-- Source: /Users/sonph36/dev/demo/NghiaNQ/claude-code-learning/output/raw_response/company_subsidiaries_VCI_VCB_20250913_105507_516970.csv
-- Rows: 10
CREATE TABLE company_subsidiaries_vci (
    id BIGINT NOT NULL,
    sub_organ_code VARCHAR(20) NOT NULL,
    ownership_percent DECIMAL(15,4) NOT NULL,
    organ_name VARCHAR(500) NOT NULL,
    type VARCHAR(100) NOT NULL
);

-- Sample data for company_subsidiaries_vci:
-- id: [24976254, 24976255, 24976256]
-- sub_organ_code: ['TB', 'VCB198', 'VCBL']
-- ownership_percent: [1.0, 0.7, 1.0]
-- organ_name: ['Ngân hàng Thương mại TNHH MTV Ngoại thương Công nghệ Số', 'Công ty TNHH Cao Ốc Vietcombank 198', 'Công ty TNHH MTV Cho Thuê Tài Chính Ngân Hàng TMCP Ngoại Thương Việt Nam']
-- type: ['công ty con', 'công ty con', 'công ty con']


-- Table: company_news_vci
-- Source: /Users/sonph36/dev/demo/NghiaNQ/claude-code-learning/output/raw_response/company_news_VCI_VCB_20250913_105507_519140.csv
-- Rows: 10
CREATE TABLE company_news_vci (
    id BIGINT NOT NULL,
    news_title VARCHAR(500) NOT NULL,
    news_sub_title DECIMAL(15,4) NULL,
    friendly_sub_title DECIMAL(15,4) NULL,
    news_image_url VARCHAR(500) NOT NULL,
    news_source_link VARCHAR(500) NOT NULL,
    created_at DECIMAL(15,4) NULL,
    public_date BIGINT NOT NULL,
    updated_at DECIMAL(15,4) NULL,
    lang_code VARCHAR(20) NOT NULL,
    news_id BIGINT NOT NULL,
    news_short_content TEXT NULL,
    news_full_content TEXT NOT NULL,
    close_price BIGINT NOT NULL,
    ref_price BIGINT NOT NULL,
    floor BIGINT NOT NULL,
    ceiling BIGINT NOT NULL,
    price_change_pct DECIMAL(15,4) NOT NULL
);

-- Sample data for company_news_vci:
-- id: [8424291, 8388233, 8369151]
-- news_title: ['VCB: Thông báo thay đổi Giấy phép thành lập và hoạt động của VCB', 'VCB: Báo cáo kết quả giao dịch cổ phiếu của tổ chức có liên quan đến người nội bộ VCBNeo', 'VCB: Thông báo nhận được Quyết định của Chi cục thuế doanh nghiệp lớn']
-- news_image_url: ['https://cdn.fiingroup.vn/medialib/127889/I/2024/11/25/16184745330570700_VCB.png', 'https://cdn.fiingroup.vn/medialib/127889/I/2024/11/25/16184745330570700_VCB.png', 'https://cdn.fiingroup.vn/medialib/127889/I/2024/11/25/16184745330570700_VCB.png']
-- news_source_link: ['https://www.hsx.vn/vi/tin-tuc/vcb-thong-bao-thay-doi-giay-phep-thanh-lap-va-hoat-dong-cua-vcb/2403591', 'https://www.hsx.vn/vi/tin-tuc/vcb-bao-cao-ket-qua-giao-dich-co-phieu-cua-to-chuc-co-lien-quan-den-nguoi-noi-bo-vcbneo/2402429', 'https://www.hsx.vn/vi/tin-tuc/vcb-thong-bao-nhan-duoc-quyet-dinh-cua-chi-cuc-thue-doanh-nghiep-lon/2401146']
-- public_date: [1757605360000, 1757083029000, 1756490734000]
-- lang_code: ['vi', 'vi', 'vi']
-- news_id: [11708428, 11703100, 11698599]
-- news_short_content: ['Báo cáo tài chính&nbsp;hợp nhất quý II/2025 vừa công bố cho thấy, động lực tăng trưởng lợi nhuận trước thuế của Ngân hàng TMCP Ngoại thương Việt Nam (Vietcombank, HOSE: VCB)&nbsp;đến từ các mảng&nbsp;kinh doanh ngoại hối, hoạt động khác.']
-- news_full_content: ['<p>Ngân hàng Thương mại Cổ phần Ngoại Thương Việt Nam thông báo thay đổi Giấy phép thành lập và hoạt động của VCB như sau:</p><table width="100%" style=\'text-align: left;border=0\'><tr><td colspan=\'2\'><hr /></td></tr><tr><td colspan=\'2\'>Tài liệu đính kèm</td></tr><tr><td>\xa0</td><td><a href="https://cmsv5.fiingroup.vn/medialib/FG/2025/2025-09/2025-09-11/VCB/20250911--VCB--Thong-bao-thay-doi-Giay-phep-thanh-lap-va-hoat-dong-cua-VCB.pdf" title="Tải về" download>20250911--VCB--Thong-bao-thay-doi-Giay-phep-thanh-lap-va-hoat-dong-cua-VCB.pdf</a></td></tr></table>', '<p>VCBNeo báo cáo kết quả giao dịch cổ phiếu của tổ chức có liên quan đến người nội bộ Ngân hàng Thương mại Cổ phần Ngoại Thương Việt Nam như sau</p><table width="100%" style=\'text-align: left;border=0\'><tr><td colspan=\'2\'><hr /></td></tr><tr><td colspan=\'2\'>Tài liệu đính kèm</td></tr><tr><td>\xa0</td><td><a href="https://cmsv5.fiingroup.vn/medialib/FG/2025/2025-09/2025-09-05/VCB/20250905--VCB--KQ-giao-dich-co-phieu-cua-to-chuc-CLQ-cua-NNBVCBNeo-Ban-cbtt.pdf" title="Tải về" download>20250905--VCB--KQ-giao-dich-co-phieu-cua-to-chuc-CLQ-cua-NNBVCBNeo-Ban-cbtt.pdf</a></td></tr></table>', '<p>CNgân hàng Thương mại Cổ phần Ngoại Thương Việt Nam thông báo nhận được Quyết định của Chi cục thuế doanh nghiệp lớn \xa0như sau:\xa0</p><table width="100%" style=\'text-align: left;border=0\'><tr><td colspan=\'2\'><hr /></td></tr><tr><td colspan=\'2\'>Tài liệu đính kèm</td></tr><tr><td>\xa0</td><td><a href="https://cmsv5.fiingroup.vn/medialib/FG/2025/2025-08/2025-08-29/VCB/20250829--VCB--CBTT-nhan-duoc-Quyet-dinh-680.QD.DNL-cua-Chi-cuc-thue-doanh-nghiep-lon.pdf" title="Tải về" download>20250829--VCB--CBTT-nhan-duoc-Quyet-dinh-680.QD.DNL-cua-Chi-cuc-thue-doanh-nghiep-lon.pdf</a></td></tr></table>']
-- close_price: [65700, 67500, 68600]
-- ref_price: [65800, 68900, 69000]
-- floor: [61200, 64100, 64200]
-- ceiling: [70400, 73700, 73800]
-- price_change_pct: [-0.00151976, -0.0203193, -0.0057971]


-- Table: price_depth_vci
-- Source: /Users/sonph36/dev/demo/NghiaNQ/claude-code-learning/output/raw_response/price_depth_VCI_VCB_20250913_105407_963236.csv
-- Rows: 13
CREATE TABLE price_depth_vci (
    price DECIMAL(15,4) NOT NULL,
    acc_volume DECIMAL(15,4) NOT NULL,
    acc_buy_volume DECIMAL(15,4) NOT NULL,
    acc_sell_volume DECIMAL(15,4) NOT NULL,
    acc_undefined_volume DECIMAL(15,4) NOT NULL
);

-- Sample data for price_depth_vci:
-- price: [66200.0, 66100.0, 66000.0]
-- acc_volume: [86100.0, 2000.0, 72900.0]
-- acc_buy_volume: [86100.0, 1100.0, 2100.0]
-- acc_sell_volume: [0.0, 900.0, 70800.0]
-- acc_undefined_volume: [0.0, 0.0, 0.0]


-- Table: intraday_tcbs_acb
-- Source: /Users/sonph36/dev/demo/NghiaNQ/claude-code-learning/output/raw_response/intraday_TCBS_ACB_20250913_105433_866898.csv
-- Rows: 100
CREATE TABLE intraday_tcbs_acb (
    time VARCHAR(100) NOT NULL,
    price DECIMAL(15,4) NOT NULL,
    volume BIGINT NOT NULL,
    match_type DECIMAL(15,4) NULL
);

-- Sample data for intraday_tcbs_acb:
-- time: ['2025-09-12 14:45:00+07:00', '2025-09-12 14:45:00+07:00', '2025-09-12 14:45:00+07:00']
-- price: [26300.0, 26300.0, 26300.0]
-- volume: [100, 500, 4800]


-- Table: finance_ratio_vci
-- Source: /Users/sonph36/dev/demo/NghiaNQ/claude-code-learning/output/raw_response/finance_ratio_VCI_VCB_year_en_20250913_105510_656792.csv
-- Rows: 13
CREATE TABLE finance_ratio_vci (
    meta VARCHAR(20) NOT NULL,
    meta.1 VARCHAR(20) NOT NULL,
    meta.2 VARCHAR(100) NOT NULL,
    chỉ tiêu cơ cấu nguồn vốn VARCHAR(100) NOT NULL,
    chỉ tiêu cơ cấu nguồn vốn.1 VARCHAR(100) NOT NULL,
    chỉ tiêu khả năng sinh lợi VARCHAR(100) NOT NULL,
    chỉ tiêu khả năng sinh lợi.1 VARCHAR(100) NOT NULL,
    chỉ tiêu khả năng sinh lợi.2 VARCHAR(100) NOT NULL,
    chỉ tiêu khả năng sinh lợi.3 VARCHAR(100) NOT NULL,
    chỉ tiêu thanh khoản VARCHAR(100) NOT NULL,
    chỉ tiêu định giá VARCHAR(100) NOT NULL,
    chỉ tiêu định giá.1 VARCHAR(100) NOT NULL,
    chỉ tiêu định giá.2 VARCHAR(100) NOT NULL,
    chỉ tiêu định giá.3 VARCHAR(100) NOT NULL,
    chỉ tiêu định giá.4 VARCHAR(100) NOT NULL,
    chỉ tiêu định giá.5 VARCHAR(100) NOT NULL,
    chỉ tiêu định giá.6 VARCHAR(100) NOT NULL,
    chỉ tiêu định giá.7 VARCHAR(100) NOT NULL
);

-- Sample data for finance_ratio_vci:
-- meta: ['ticker', 'VCB', 'VCB']
-- meta.1: ['yearReport', '2024', '2023']
-- meta.2: ['lengthReport', '5', '5']
-- chỉ tiêu cơ cấu nguồn vốn: ['Fixed Asset-To-Equity', '0.041246171534655304', '0.046712662650999166']
-- chỉ tiêu cơ cấu nguồn vốn.1: ["Owners' Equity/Charter Capital", '2.3482144266343346', '1.9748573770956155']
-- chỉ tiêu khả năng sinh lợi: ['Net Profit Margin (%)', '0.6106116271176621', '0.6160512430337524']
-- chỉ tiêu khả năng sinh lợi.1: ['ROE (%)', '0.1874367151', '0.2198801657']
-- chỉ tiêu khả năng sinh lợi.2: ['ROA (%)', '0.0172478571', '0.01809503']
-- chỉ tiêu khả năng sinh lợi.3: ['Dividend yield (%)', '0.0', '0.0']
-- chỉ tiêu thanh khoản: ['Financial Leverage', '10.630866759498211', '11.14831511176239']
-- chỉ tiêu định giá: ['Market Capital (Bn. VND)', '367762207540000', '509725126560000']
-- chỉ tiêu định giá.1: ['Outstanding Share (Mil. Shares)', '5589091300', '5589091300']
-- chỉ tiêu định giá.2: ['P/E', '11.8215034267', '16.7480098322']
-- chỉ tiêu định giá.3: ['P/B', '1.87525754', '3.0907665458']
-- chỉ tiêu định giá.4: ['P/S', '5.3626461499', '7.5265662963']
-- chỉ tiêu định giá.5: ['P/Cash Flow', '6.2203078121', '-13.2253474774']
-- chỉ tiêu định giá.6: ['EPS (VND)', '6053.110279304258', '5910.299407705149']
-- chỉ tiêu định giá.7: ['BVPS (VND)', '35088.5137625145', '29507.2431541779']


-- Table: company_affiliate_vci
-- Source: /Users/sonph36/dev/demo/NghiaNQ/claude-code-learning/output/raw_response/company_affiliate_VCI_FPT_20250913_105507_757437.csv
-- Rows: 4
CREATE TABLE company_affiliate_vci (
    id BIGINT NOT NULL,
    sub_organ_code VARCHAR(20) NOT NULL,
    organ_name VARCHAR(100) NOT NULL,
    ownership_percent DECIMAL(15,4) NOT NULL
);

-- Sample data for company_affiliate_vci:
-- id: [24971959, 24971960, 24971961]
-- sub_organ_code: ['FOCC', 'FPTR', 'FPTS']
-- organ_name: ['Công ty Cổ phần Dịch vụ Trực tuyến FPT', 'Công ty Cổ phần Bán lẻ Kỹ thuật số FPT', 'Công ty Cổ phần Chứng khoán FPT']
-- ownership_percent: [0.2386, 0.4654, 0.1758]


-- Table: history_vci_indices
-- Source: /Users/sonph36/dev/demo/NghiaNQ/claude-code-learning/output/raw_response/history_VCI_indices_VNINDEX_1D_20250913_105427_468475.csv
-- Rows: 22
CREATE TABLE history_vci_indices (
    time VARCHAR(20) NOT NULL,
    open DECIMAL(15,4) NOT NULL,
    high DECIMAL(15,4) NOT NULL,
    low DECIMAL(15,4) NOT NULL,
    close DECIMAL(15,4) NOT NULL,
    volume BIGINT NOT NULL
);

-- Sample data for history_vci_indices:
-- time: ['2024-12-02', '2024-12-03', '2024-12-04']
-- open: [1255.73, 1251.43, 1247.34]
-- high: [1258.05, 1253.83, 1247.78]
-- low: [1247.74, 1244.91, 1239.82]
-- close: [1251.21, 1249.83, 1240.41]
-- volume: [352806149, 439728204, 465502194]


-- Table: history_vci_bonds
-- Source: /Users/sonph36/dev/demo/NghiaNQ/claude-code-learning/output/raw_response/history_VCI_bonds_CII424002_1W_20250913_105409_191538.csv
-- Rows: 5
CREATE TABLE history_vci_bonds (
    time VARCHAR(20) NOT NULL,
    open DECIMAL(15,4) NOT NULL,
    high DECIMAL(15,4) NOT NULL,
    low DECIMAL(15,4) NOT NULL,
    close DECIMAL(15,4) NOT NULL,
    volume BIGINT NOT NULL
);

-- Sample data for history_vci_bonds:
-- time: ['2024-12-08', '2024-12-15', '2024-12-22']
-- open: [122.0, 121.0, 121.0]
-- high: [122.0, 122.0, 122.05]
-- low: [120.0, 121.0, 120.0]
-- close: [121.0, 122.0, 120.2]
-- volume: [17770, 48737, 22566]


-- Table: all_symbols_20250913
-- Source: /Users/sonph36/dev/demo/NghiaNQ/claude-code-learning/output/raw_response/all_symbols_20250913_105405_546416.csv
-- Rows: 1719
CREATE TABLE all_symbols_20250913 (
    symbol VARCHAR(20) NOT NULL,
    organ_name VARCHAR(500) NULL
);

-- Sample data for all_symbols_20250913:
-- symbol: ['YTC', 'YEG', 'YBM']
-- organ_name: ['Công ty Cổ phần Xuất nhập khẩu Y tế Thành phố Hồ Chí Minh', 'Công ty Cổ phần Tập đoàn Yeah1', 'Công ty Cổ phần Khoáng sản Công nghiệp Yên Bái']


-- Table: symbols_by_exchange
-- Source: /Users/sonph36/dev/demo/NghiaNQ/claude-code-learning/output/raw_response/symbols_by_exchange_20250913_105405_713575.csv
-- Rows: 3009
CREATE TABLE symbols_by_exchange (
    symbol VARCHAR(20) NOT NULL,
    exchange VARCHAR(20) NOT NULL,
    type VARCHAR(20) NOT NULL,
    organ_short_name VARCHAR(100) NULL,
    organ_name VARCHAR(500) NULL,
    product_grp_id VARCHAR(20) NULL
);

-- Sample data for symbols_by_exchange:
-- symbol: ['YTC', 'YEG', 'YBM']
-- exchange: ['UPCOM', 'HSX', 'HSX']
-- type: ['STOCK', 'STOCK', 'STOCK']
-- organ_short_name: ['XNK Y tế TP.HCM', 'Tập đoàn Yeah1', 'Khoáng sản CN Yên Bái']
-- organ_name: ['Công ty Cổ phần Xuất nhập khẩu Y tế Thành phố Hồ Chí Minh', 'Công ty Cổ phần Tập đoàn Yeah1', 'Công ty Cổ phần Khoáng sản Công nghiệp Yên Bái']
-- product_grp_id: ['UPX', 'STO', 'STO']


-- Table: company_officers_working
-- Source: /Users/sonph36/dev/demo/NghiaNQ/claude-code-learning/output/raw_response/company_officers_working_VCI_FPT_20250913_105507_759453.csv
-- Rows: 17
CREATE TABLE company_officers_working (
    id BIGINT NOT NULL,
    officer_name VARCHAR(100) NOT NULL,
    officer_position VARCHAR(100) NOT NULL,
    position_short_name VARCHAR(100) NOT NULL,
    update_date VARCHAR(20) NOT NULL,
    officer_own_percent DECIMAL(15,4) NOT NULL,
    quantity BIGINT NOT NULL
);

-- Sample data for company_officers_working:
-- id: [9, 10, 11]
-- officer_name: ['Trương Gia Bình', 'Bùi Quang Ngọc', 'Đỗ Cao Bảo']
-- officer_position: ['Chủ tịch Hội đồng Quản trị', 'Phó Chủ tịch Hội đồng Quản trị', 'Thành viên Hội đồng Quản trị']
-- position_short_name: ['Chủ tịch HĐQT', 'Phó Chủ tịch HĐQT', 'TV HĐQT']
-- update_date: ['2025-08-12', '2025-08-12', '2025-08-12']
-- officer_own_percent: [0.0689, 0.0148, 0.0093]
-- quantity: [102041710, 21961492, 13821131]


-- Table: company_ratio_summary
-- Source: /Users/sonph36/dev/demo/NghiaNQ/claude-code-learning/output/raw_response/company_ratio_summary_VCI_VCB_20250913_105507_527628.csv
-- Rows: 1
CREATE TABLE company_ratio_summary (
    symbol VARCHAR(20) NOT NULL,
    year_report BIGINT NOT NULL,
    length_report BIGINT NOT NULL,
    update_date BIGINT NOT NULL,
    revenue BIGINT NOT NULL,
    revenue_growth DECIMAL(15,4) NOT NULL,
    net_profit BIGINT NOT NULL,
    net_profit_growth DECIMAL(15,4) NOT NULL,
    ebit_margin BIGINT NOT NULL,
    roe DECIMAL(15,4) NOT NULL,
    roic BIGINT NOT NULL,
    roa DECIMAL(15,4) NOT NULL,
    pe DECIMAL(15,4) NOT NULL,
    pb DECIMAL(15,4) NOT NULL,
    eps DECIMAL(15,4) NOT NULL,
    current_ratio BIGINT NOT NULL,
    cash_ratio BIGINT NOT NULL,
    quick_ratio BIGINT NOT NULL,
    interest_coverage DECIMAL(15,4) NULL,
    ae DECIMAL(15,4) NOT NULL,
    fae DECIMAL(15,4) NOT NULL,
    net_profit_margin DECIMAL(15,4) NOT NULL,
    gross_margin BIGINT NOT NULL,
    ev BIGINT NOT NULL,
    issue_share BIGINT NOT NULL,
    ps DECIMAL(15,4) NOT NULL,
    pcf DECIMAL(15,4) NOT NULL,
    bvps DECIMAL(15,4) NOT NULL,
    ev_per_ebitda BIGINT NOT NULL,
    at BIGINT NOT NULL,
    fat BIGINT NOT NULL,
    acp DECIMAL(15,4) NULL,
    dso BIGINT NOT NULL,
    dpo BIGINT NOT NULL,
    eps_ttm DECIMAL(15,4) NOT NULL,
    charter_capital BIGINT NOT NULL,
    rtq4 BIGINT NOT NULL,
    charter_capital_ratio DECIMAL(15,4) NOT NULL,
    rtq10 DECIMAL(15,4) NOT NULL,
    dividend BIGINT NOT NULL,
    ebitda BIGINT NOT NULL,
    ebit BIGINT NOT NULL,
    le BIGINT NOT NULL,
    de DECIMAL(15,4) NOT NULL,
    ccc DECIMAL(15,4) NULL,
    rtq17 BIGINT NOT NULL
);

-- Sample data for company_ratio_summary:
-- symbol: ['VCB']
-- year_report: [2025]
-- length_report: [2]
-- update_date: [1755100661750]
-- revenue: [25217499000000]
-- revenue_growth: [0.1029970772927282]
-- net_profit: [8831885000000]
-- net_profit_growth: [0.0877490666198324]
-- ebit_margin: [0]
-- roe: [0.1721818224]
-- roic: [0]
-- roa: [0.0166133201]
-- pe: [15.8627234865]
-- pb: [2.5734791776]
-- eps: [1056.9923914755798]
-- current_ratio: [0]
-- cash_ratio: [0]
-- quick_ratio: [0]
-- ae: [10.374936124973477]
-- fae: [0.0372763206816999]
-- net_profit_margin: [0.623712234975345]
-- gross_margin: [0]
-- ev: [549803421185200]
-- issue_share: [8355675094]
-- ps: [7.890467066]
-- pcf: [4.341710925]
-- bvps: [25568.499085539]
-- ev_per_ebitda: [0]
-- at: [0]
-- fat: [0]
-- dso: [0]
-- dpo: [0]
-- eps_ttm: [4148.089705793]
-- charter_capital: [83556750940000]
-- rtq4: [0]
-- charter_capital_ratio: [2.5581346760776764]
-- rtq10: [9.374936125]
-- dividend: [0]
-- ebitda: [0]
-- ebit: [0]
-- le: [0]
-- de: [9.374936125]
-- rtq17: [0]


-- Table: history_tcbs_indices
-- Source: /Users/sonph36/dev/demo/NghiaNQ/claude-code-learning/output/raw_response/history_TCBS_indices_HNXINDEX_1D_20250913_105507_415832.csv
-- Rows: 250
CREATE TABLE history_tcbs_indices (
    time VARCHAR(20) NOT NULL,
    open DECIMAL(15,4) NOT NULL,
    high DECIMAL(15,4) NOT NULL,
    low DECIMAL(15,4) NOT NULL,
    close DECIMAL(15,4) NOT NULL,
    volume BIGINT NOT NULL
);

-- Sample data for history_tcbs_indices:
-- time: ['2024-01-02', '2024-01-03', '2024-01-04']
-- open: [230.69, 230.12, 231.63]
-- high: [232.4, 231.64, 233.66]
-- low: [229.7, 228.81, 231.63]
-- close: [229.99, 231.64, 232.56]
-- volume: [59650589, 58217233, 112056059]


-- Table: history_tcbs_futures
-- Source: /Users/sonph36/dev/demo/NghiaNQ/claude-code-learning/output/raw_response/history_TCBS_futures_VN30F1M_1D_20250913_105456_431032.csv
-- Rows: 250
CREATE TABLE history_tcbs_futures (
    time VARCHAR(20) NOT NULL,
    open DECIMAL(15,4) NOT NULL,
    high DECIMAL(15,4) NOT NULL,
    low DECIMAL(15,4) NOT NULL,
    close DECIMAL(15,4) NOT NULL,
    volume BIGINT NOT NULL
);

-- Sample data for history_tcbs_futures:
-- time: ['2024-01-02', '2024-01-03', '2024-01-04']
-- open: [1138.5, 1130.5, 1146.0]
-- high: [1141.8, 1148.3, 1171.0]
-- low: [1131.0, 1126.5, 1145.5]
-- close: [1133.5, 1148.3, 1156.5]
-- volume: [167307, 173569, 260804]


-- Table: intraday_vci_acb
-- Source: /Users/sonph36/dev/demo/NghiaNQ/claude-code-learning/output/raw_response/intraday_VCI_ACB_20250913_105408_777328.csv
-- Rows: 100
CREATE TABLE intraday_vci_acb (
    time VARCHAR(100) NOT NULL,
    price DECIMAL(15,4) NOT NULL,
    volume BIGINT NOT NULL,
    match_type VARCHAR(20) NOT NULL,
    id BIGINT NOT NULL
);

-- Sample data for intraday_vci_acb:
-- time: ['2025-09-12 14:45:00+07:00', '2025-09-12 14:45:00+07:00', '2025-09-12 14:45:00+07:00']
-- price: [26.3, 26.3, 26.3]
-- volume: [500, 10000, 7200]
-- match_type: ['Sell', 'Sell', 'Sell']
-- id: [364166666, 364166552, 364166557]

```
