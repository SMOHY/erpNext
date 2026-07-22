# Đơn giản hóa biểu mẫu cho SME/micro Việt Nam (C4)

Mục tiêu: giảm "nhiễu" trên các form chính (Hóa đơn bán hàng, POS, Mặt hàng) để
chủ cửa hàng không chuyên không bị rối. Cách tiếp cận **không sửa schema gốc**,
chỉ dùng **Property Setter** (qua "Customize Form") hoặc Client Script — đều có
thể bật/tắt mà không đụng vào code DocType.

## Nguyên tắc

- Ẩn field bằng Property Setter `hidden = 1` thay vì xóa — an toàn, có thể hoàn tác.
- Gom field nâng cao vào section "collapsible" thay vì ẩn hẳn nếu thỉnh thoảng cần.
- Field nào còn cần cho nghiệp vụ kế toán/thuế thì **giữ**, chỉ ẩn cái không liên quan
  đến bán lẻ tiền mặt đơn giản.

## Sales Invoice — field gây nhiễu (đề xuất ẩn)

| Field | Lý do ẩn |
|---|---|
| `is_pos` đã có; các field liên quan kênh bán phức tạp | SME bán lẻ ít dùng |
| `sales_partner`, `commission_rate`, `total_commission` | Không có đại lý/hoa hồng |
| `project` | Không quản lý dự án |
| `cost_center` (ở cấp dòng) | Một cửa hàng = một cost center mặc định |
| `scan_barcode` giữ lại | Hữu ích cho bán lẻ |
| Section `Sales Team` | Không dùng |
| `tc_name` / `terms` (Điều khoản) | Bán lẻ tiền mặt không cần |
| `shipping_rule`, `incoterm` | Không giao vận quốc tế |

## POS (POS Profile / màn hình POS) — đề xuất

- Ẩn lựa chọn `loyalty_program` nếu cửa hàng không có tích điểm.
- Ẩn `campaign`, `sales_partner` trong POS Profile.
- Bật mặc định `allow_rate_change = 0` để nhân viên không sửa giá tùy tiện.

## Item — field gây nhiễu (đề xuất ẩn cho hàng bán lẻ đơn giản)

| Field | Lý do ẩn |
|---|---|
| `is_fixed_asset` | Không phải tài sản cố định |
| Section `Manufacturing` (BOM, `is_sub_contracted_item`) | Không sản xuất |
| Section `Quality` (`inspection_required_*`) | Không kiểm định |
| `variant_of`, `has_variants` | Hàng đơn giản, không biến thể |
| `weightage`, `warranty_period` | Không bảo hành |

## Ví dụ Property Setter (3 mẫu)

> Tạo bằng tay: **Customize Form** → chọn DocType → đổi thuộc tính field; hoặc tạo
> bản ghi `Property Setter` như dưới (có thể đóng gói thành fixture). Tất cả idempotent
> nếu kiểm tra `frappe.db.exists("Property Setter", name)` trước khi tạo.

```python
import frappe

PROPERTY_SETTERS = [
	# 1. Ẩn nhóm "Sales Team" trên Hóa đơn bán hàng
	{
		"doctype": "Property Setter",
		"doctype_or_field": "DocField",
		"doc_type": "Sales Invoice",
		"field_name": "sales_team_section_break",
		"property": "hidden",
		"property_type": "Check",
		"value": "1",
	},
	# 2. Ẩn "Điều khoản" (terms) trên Hóa đơn bán hàng
	{
		"doctype": "Property Setter",
		"doctype_or_field": "DocField",
		"doc_type": "Sales Invoice",
		"field_name": "tc_name",
		"property": "hidden",
		"property_type": "Check",
		"value": "1",
	},
	# 3. Ẩn nhóm "Manufacturing" trên Mặt hàng
	{
		"doctype": "Property Setter",
		"doctype_or_field": "DocField",
		"doc_type": "Item",
		"field_name": "manufacturing",
		"property": "hidden",
		"property_type": "Check",
		"value": "1",
	},
]

def apply_vn_property_setters():
	for ps in PROPERTY_SETTERS:
		name = f"{ps['doc_type']}-{ps['field_name']}-{ps['property']}"
		if frappe.db.exists("Property Setter", name):
			continue
		frappe.get_doc(ps).insert(ignore_permissions=True)
```

> Lưu ý: tên field section (`sales_team_section_break`, `manufacturing`) cần đối
> chiếu với `.json` DocType thực tế trước khi áp dụng — kiểm tra qua Customize Form.

## Cách áp dụng

1. Thủ công (khuyến nghị cho thử nghiệm): **Customize Form** trong Desk.
2. Bằng code: gọi `apply_vn_property_setters()` trong `bench console`, rồi
   `bench --site <site> clear-cache`.
3. Đóng gói: thêm các Property Setter vào fixtures (xem hướng dẫn tích hợp).
