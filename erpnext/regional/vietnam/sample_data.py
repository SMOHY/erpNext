# Copyright (c) 2026, Frappe Technologies Pvt. Ltd. and Contributors
# License: GNU General Public License v3. See license.txt

"""Dữ liệu mẫu cho cửa hàng bán lẻ Việt Nam (demo nhanh).

Tạo vài bản ghi mẫu để người dùng mới có thể thử ngay: khách hàng, mặt hàng
(giá VND), nhà cung cấp. Hàm hoàn toàn idempotent — kiểm tra tồn tại trước khi tạo.

Cách dùng (chạy 1 lần, KHÔNG chạy tự động):

    from erpnext.regional.vietnam.sample_data import create_vn_sample_data
    create_vn_sample_data()
"""

import frappe
from frappe.utils import flt

DEFAULT_ITEM_GROUP = "Products"
DEFAULT_UOM = "Nos"
SELLING_PRICE_LIST = "Standard Selling"

SAMPLE_CUSTOMERS = [
	{"customer_name": "Khách lẻ", "customer_group": "Individual", "territory": "Vietnam"},
	{"customer_name": "Quán Cà phê Sài Gòn", "customer_group": "Commercial", "territory": "Vietnam"},
	{"customer_name": "Cửa hàng Tạp hóa Minh Anh", "customer_group": "Commercial", "territory": "Vietnam"},
]

SAMPLE_SUPPLIERS = [
	{"supplier_name": "Công ty TNHH Phân phối Hà Nội", "supplier_group": "Local"},
]

# (item_code, item_name, đơn giá bán VND)
SAMPLE_ITEMS = [
	("TRA-XANH", "Trà xanh đóng chai 500ml", 12000),
	("CAFE-SUA", "Cà phê sữa lon 180ml", 15000),
	("BANH-MI", "Bánh mì thịt", 25000),
	("NUOC-SUOI", "Nước suối 500ml", 8000),
	("MI-GOI", "Mì gói (thùng 30)", 120000),
]


def create_vn_sample_data(verbose: bool = False):
	"""Tạo toàn bộ dữ liệu mẫu. Idempotent."""
	_ensure_territory_vietnam()
	created = {
		"customers": _create_customers(),
		"suppliers": _create_suppliers(),
		"items": _create_items(),
	}
	if verbose:
		frappe.msgprint(f"Đã tạo dữ liệu mẫu Việt Nam: {created}")
	return created


def _ensure_territory_vietnam():
	if not frappe.db.exists("Territory", "Vietnam"):
		parent = "All Territories" if frappe.db.exists("Territory", "All Territories") else None
		doc = frappe.get_doc(
			{
				"doctype": "Territory",
				"territory_name": "Vietnam",
				"parent_territory": parent,
				"is_group": 0,
			}
		)
		doc.insert(ignore_permissions=True)


def _create_customers():
	count = 0
	for row in SAMPLE_CUSTOMERS:
		if frappe.db.exists("Customer", {"customer_name": row["customer_name"]}):
			continue
		group = row["customer_group"]
		if not frappe.db.exists("Customer Group", group):
			group = frappe.db.get_single_value("Selling Settings", "customer_group") or "All Customer Groups"
		territory = row["territory"] if frappe.db.exists("Territory", row["territory"]) else "All Territories"
		frappe.get_doc(
			{
				"doctype": "Customer",
				"customer_name": row["customer_name"],
				"customer_type": "Individual",
				"customer_group": group,
				"territory": territory,
			}
		).insert(ignore_permissions=True)
		count += 1
	return count


def _create_suppliers():
	count = 0
	for row in SAMPLE_SUPPLIERS:
		if frappe.db.exists("Supplier", {"supplier_name": row["supplier_name"]}):
			continue
		group = row["supplier_group"]
		if not frappe.db.exists("Supplier Group", group):
			group = "All Supplier Groups"
		frappe.get_doc(
			{
				"doctype": "Supplier",
				"supplier_name": row["supplier_name"],
				"supplier_group": group,
			}
		).insert(ignore_permissions=True)
		count += 1
	return count


def _create_items():
	count = 0
	item_group = DEFAULT_ITEM_GROUP if frappe.db.exists("Item Group", DEFAULT_ITEM_GROUP) else "All Item Groups"
	for item_code, item_name, rate in SAMPLE_ITEMS:
		if not frappe.db.exists("Item", item_code):
			frappe.get_doc(
				{
					"doctype": "Item",
					"item_code": item_code,
					"item_name": item_name,
					"item_group": item_group,
					"stock_uom": DEFAULT_UOM,
					"is_stock_item": 1,
				}
			).insert(ignore_permissions=True)
			count += 1
		_set_item_price(item_code, rate)
	return count


def _set_item_price(item_code: str, rate: float):
	"""Tạo Item Price (giá bán VND) nếu chưa có. Idempotent."""
	if not frappe.db.exists("Price List", SELLING_PRICE_LIST):
		return
	exists = frappe.db.exists(
		"Item Price",
		{"item_code": item_code, "price_list": SELLING_PRICE_LIST},
	)
	if exists:
		return
	frappe.get_doc(
		{
			"doctype": "Item Price",
			"item_code": item_code,
			"price_list": SELLING_PRICE_LIST,
			"price_list_rate": flt(rate),
		}
	).insert(ignore_permissions=True)
