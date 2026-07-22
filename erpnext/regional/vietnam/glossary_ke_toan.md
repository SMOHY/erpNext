# Glossary kế toán / ERP — Tiếng Anh → Tiếng Việt chuẩn

Bảng thuật ngữ song ngữ chuẩn hóa cho ERPNext theo chế độ kế toán Việt Nam
(Thông tư 200/2014/TT-BTC và Thông tư 133/2016/TT-BTC).

Mục đích: thống nhất cách dịch các thuật ngữ nghiệp vụ trong `erpnext/locale/vi.po`.
Cột "Thuật ngữ chuẩn" là cách dịch được ưu tiên (enforce). Cột "Ghi chú" giải thích
hoặc cảnh báo các bản dịch máy/sai thường gặp đã được thay thế.

Quy ước chung:
- Ưu tiên thuật ngữ trong báo cáo tài chính và sổ kế toán theo TT200/TT133.
- "Reconciliation/Reconcile" = **Đối chiếu** (không dùng "hòa giải", hạn chế "đối soát").
- "Ledger" = **Sổ** (Sổ cái, Sổ kho, Sổ kế toán).
- "Voucher" = **Chứng từ**; "Entry" (kế toán) = **Bút toán / Chứng từ ghi sổ**.
- "Qty / Quantity" = **Số lượng**; "Rate" (đơn giá dòng) = **Đơn giá**; "Amount" = **Số tiền / Thành tiền**.

---

## 1. Kế toán (Accounting & Finance)

| English | Thuật ngữ chuẩn (VI) | Ghi chú |
|---|---|---|
| Accounting | Kế toán | |
| Account | Tài khoản | |
| Chart of Accounts | Hệ thống tài khoản | Tránh "Sơ đồ tài khoản" (dịch máy) |
| Accounting Ledger | Sổ kế toán | |
| General Ledger | Sổ cái | |
| Stock Ledger | Sổ kho | |
| Journal Entry | Chứng từ ghi sổ (Bút toán) | TT200: chứng từ ghi sổ / bút toán nhật ký |
| Voucher | Chứng từ | |
| Voucher No | Số chứng từ | |
| Voucher Type | Loại chứng từ | |
| Payment Entry | Chứng từ thanh toán (Bút toán thanh toán) | |
| Debit | Nợ | Trong cặp Nợ/Có |
| Credit | Có | Trong cặp Nợ/Có |
| Debit Note | Giấy báo Nợ | |
| Credit Note | Giấy báo Có | Tránh "Ghi chú tín dụng" (dịch máy) |
| Receivable | Phải thu khách hàng | |
| Accounts Receivable | Các khoản phải thu | Tránh "Phải thu Tài khoản" |
| Payable | Phải trả người bán | |
| Accounts Payable | Các khoản phải trả | Tránh "Phải trả Tài khoản" |
| Outstanding | Còn phải thanh toán | |
| Outstanding Amount | Số tiền còn phải thanh toán | |
| Trial Balance | Bảng cân đối số phát sinh | Tránh "Số dư dùng thử" (dịch máy nghiêm trọng) |
| Balance Sheet | Bảng cân đối kế toán | |
| Profit and Loss | Kết quả kinh doanh | Tránh "Lợi nhuận và lỗ" |
| Profit and Loss Statement | Báo cáo kết quả hoạt động kinh doanh | |
| Cash Flow | Lưu chuyển tiền tệ | Tránh "Dòng tiền" trong tiêu đề báo cáo |
| Cost Center | Trung tâm chi phí | Giữ nhất quán |
| Write Off | Xóa sổ | Tránh "Viết tắt" (dịch sai nghiêm trọng) |
| Opening Balance | Số dư đầu kỳ | |
| Closing Balance | Số dư cuối kỳ | |
| Fiscal Year | Năm tài chính | |
| Period Closing Voucher | Chứng từ kết chuyển cuối kỳ | |
| Asset | Tài sản | |
| Liability | Nợ phải trả | |
| Equity | Vốn chủ sở hữu | |
| Income | Thu nhập | |
| Revenue | Doanh thu | |
| Expense | Chi phí | |
| Gross Profit | Lợi nhuận gộp | |
| Cost of Goods Sold | Giá vốn hàng bán | |
| Retained Earnings | Lợi nhuận chưa phân phối | Tránh "Lợi nhuận giữ lại" |
| Depreciation | Khấu hao | |
| Capital Work in Progress | Xây dựng cơ bản dở dang | Tránh "Vốn đang thực hiện" |
| Deferred Revenue | Doanh thu chưa thực hiện | |
| Deferred Expense | Chi phí trả trước | |
| Budget | Ngân sách | |
| Currency | Tiền tệ | |
| Exchange Rate | Tỷ giá hối đoái | |
| Bank Account | Tài khoản ngân hàng | |
| Bank Statement | Sao kê ngân hàng | |
| Bank Reconciliation | Đối chiếu ngân hàng | Tránh "đối soát" |
| Reconcile | Đối chiếu | Tránh "Hòa giải" (sai nghĩa) |
| Reconciliation | Đối chiếu | |
| Cheque | Séc | |
| Loan | Khoản vay | "Cho vay" chỉ đúng khi là động từ |
| Dunning | Nhắc nợ | Tránh để nguyên "Dunning" |
| Mode of Payment | Phương thức thanh toán | |
| Payment Terms | Điều khoản thanh toán | |
| In Words | Bằng chữ | |
| Posting Date | Ngày hạch toán | Tránh "Ngày đăng" |
| Due Date | Ngày đến hạn | |
| Party | Đối tượng | TK công nợ: đối tượng (KH/NCC) |
| Party Type | Loại đối tượng | |
| Difference Amount | Số tiền chênh lệch | |
| Round Off | Làm tròn | |
| Rounded Total | Tổng làm tròn | |

## 2. Bán hàng (Selling / Sales)

| English | Thuật ngữ chuẩn (VI) | Ghi chú |
|---|---|---|
| Sales | Bán hàng | |
| Selling | Bán hàng | |
| Customer | Khách hàng | |
| Quotation | Báo giá | |
| Sales Order | Đơn bán hàng | |
| Sales Invoice | Hóa đơn bán hàng | |
| Sales Return | Hàng bán bị trả lại | |
| Delivery Note | Phiếu giao hàng | |
| Delivery Date | Ngày giao hàng | |
| Invoice | Hóa đơn | |
| Lead | Khách hàng tiềm năng | Tránh "Chì" (dịch sai nghiêm trọng) |
| Lead Source | Nguồn khách hàng tiềm năng | |
| Opportunity | Cơ hội | |
| Campaign | Chiến dịch | |
| Sales Partner | Đối tác bán hàng | |
| Sales Person | Nhân viên bán hàng | |
| Territory | Khu vực | "Lãnh thổ" mang nghĩa địa lý/chính trị |
| Price List | Bảng giá | |
| Pricing Rule | Quy tắc định giá | |
| Discount | Chiết khấu | |
| Discount Amount | Số tiền chiết khấu | |
| Terms and Conditions | Điều khoản và điều kiện | |

## 3. Mua hàng (Buying / Purchasing)

| English | Thuật ngữ chuẩn (VI) | Ghi chú |
|---|---|---|
| Buying | Mua hàng | |
| Purchasing | Mua hàng | |
| Supplier | Nhà cung cấp | |
| Purchase Order | Đơn mua hàng | |
| Purchase Invoice | Hóa đơn mua hàng | |
| Purchase Receipt | Phiếu nhập kho mua hàng | Tránh "Biên nhận mua hàng" |
| Material Request | Yêu cầu vật tư | |
| Goods Received Note | Phiếu nhập kho | |
| Goods In Transit | Hàng đang đi đường | |
| Landed Cost | Chi phí mua hàng (nhập kho) | Tránh "Chi phí hạ tầng" (sai nghĩa) |

## 4. Tồn kho (Inventory / Stock)

| English | Thuật ngữ chuẩn (VI) | Ghi chú |
|---|---|---|
| Stock | Kho / Tồn kho | |
| Inventory | Hàng tồn kho | |
| Warehouse | Kho | |
| Default Warehouse | Kho mặc định | |
| Bin | Vị trí kho (ngăn kho) | Tránh chỉ "Kho chứa" gây trùng |
| Item | Mặt hàng | |
| Item Code | Mã mặt hàng | |
| Item Name | Tên mặt hàng | |
| Item Group | Nhóm mặt hàng | |
| UOM | Đơn vị tính | Tránh "Đơn vị đo" |
| Stock UOM | Đơn vị tính tồn kho | Không để nguyên "UOM" |
| Conversion Factor | Hệ số chuyển đổi | |
| Stock Entry | Phiếu xuất/nhập kho | Tránh "Bút toán tồn kho" |
| Stock Reconciliation | Đối chiếu tồn kho | |
| Stock Adjustment | Điều chỉnh tồn kho | |
| Stock In Hand | Tồn kho hiện có | Tránh "Tồn kho trong tay" (dịch máy) |
| Stock Value | Giá trị tồn kho | |
| Valuation | Định giá | |
| Valuation Rate | Đơn giá vốn | Tránh "Tỷ giá định giá" (Tỷ giá = exchange rate) |
| Batch | Lô | |
| Serial No | Số sê-ri | |
| Quantity | Số lượng | |
| Qty | Số lượng | |
| Actual Qty | Số lượng thực tế | |
| Available Qty | Số lượng khả dụng | |
| Reserved Qty | Số lượng đã giữ chỗ | Tránh "dự trữ" gây nhầm safety stock |
| Projected Qty | Số lượng dự kiến | |
| Reorder Level | Mức đặt hàng lại | |
| Safety Stock | Tồn kho an toàn | |
| Putaway Rule | Quy tắc cất kho | Tránh "Quy tắc đặt hàng" (sai nghĩa) |
| Pick List | Phiếu lấy hàng | |
| Packing Slip | Phiếu đóng gói | |
| Shipment | Lô hàng vận chuyển | |
| Lead Time | Thời gian chờ | |

## 5. Sản xuất (Manufacturing)

| English | Thuật ngữ chuẩn (VI) | Ghi chú |
|---|---|---|
| Manufacture | Sản xuất | |
| Manufacturing | Sản xuất | |
| Production | Sản xuất | |
| BOM | Định mức nguyên vật liệu (BOM) | |
| Bill of Materials | Định mức nguyên vật liệu | Tránh "Hóa đơn vật liệu" (sai nghĩa) |
| Work Order | Lệnh sản xuất | Tránh "Đơn hàng công việc" |
| Job Card | Phiếu công việc | |
| Operation | Công đoạn | |
| Routing | Quy trình công nghệ | Tránh "Định tuyến" (mạng máy tính) |
| Workstation | Trạm làm việc | |
| Capacity Planning | Hoạch định công suất | |
| Raw Material | Nguyên vật liệu | |
| Finished Good | Thành phẩm | |
| Work In Progress | Sản phẩm dở dang | Tránh chỉ "Đang thực hiện" trong ngữ cảnh kho |
| Scrap | Phế liệu | |
| Repack | Đóng gói lại | |
| Subcontracting | Gia công | Tránh "Ký gửi" (sai nghĩa) |
| Subcontracting Order | Đơn gia công | |
| Subcontracting Receipt | Phiếu nhập kho gia công | |

## 6. Thuế (Tax)

| English | Thuật ngữ chuẩn (VI) | Ghi chú |
|---|---|---|
| Tax | Thuế | |
| Taxes | Thuế | |
| VAT / GST | Thuế GTGT | Thuế giá trị gia tăng |
| Tax Rate | Thuế suất | |
| Tax Category | Nhóm thuế | |
| Tax Amount | Tiền thuế | |
| Item Tax | Thuế mặt hàng | |
| Item Tax Template | Mẫu thuế mặt hàng | |
| Tax Template | Mẫu thuế | |
| Tax Withholding | Khấu trừ thuế | |
| Sales Taxes and Charges | Thuế và phí bán hàng | |
| Purchase Taxes and Charges | Thuế và phí mua hàng | |
| Total Taxes and Charges | Tổng thuế và phí | |

## 7. Tổng tiền & dòng chứng từ (Totals / Document lines)

| English | Thuật ngữ chuẩn (VI) | Ghi chú |
|---|---|---|
| Rate | Đơn giá | |
| Amount | Thành tiền / Số tiền | |
| Net Amount | Thành tiền chưa thuế | Tránh "Số tiền ròng" |
| Net Total | Cộng tiền hàng | Tránh "Tổng ròng" |
| Total Amount | Tổng số tiền | |
| Grand Total | Tổng cộng | |
| Total | Tổng | |
| Group | Nhóm | |
