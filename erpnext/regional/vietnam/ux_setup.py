# Copyright (c) 2026, Frappe Technologies Pvt. Ltd. and Contributors
# License: GNU General Public License v3. See license.txt

"""Thiết lập trải nghiệm đơn giản (UX) cho doanh nghiệp siêu nhỏ/nhỏ/vừa tại Việt Nam.

Mục tiêu: ẩn các module nặng (Sản xuất, Chất lượng, Tài sản, Gia công, CRM nâng cao...)
để người dùng không chuyên không bị "ngợp" khi mới dùng ERP.

Cách dùng (chạy 1 lần trên site, ví dụ trong `bench console` hoặc qua patch):

    from erpnext.regional.vietnam.ux_setup import setup_vn_simple_ux
    setup_vn_simple_ux()

Tất cả hàm đều idempotent (kiểm tra tồn tại trước khi tạo / cập nhật).
"""

import frappe

# Tên Module Profile dành cho cửa hàng/SME Việt Nam
VN_MODULE_PROFILE = "VN Cửa hàng đơn giản"

# Các module nặng cần ẩn khỏi người dùng SME/micro.
# Đây là các giá trị "module name" như khai báo trong từng app (Frappe `Module Def`).
HEAVY_MODULES_TO_HIDE = [
	"Manufacturing",
	"Quality Management",
	"Assets",
	"Subcontracting",
	"Projects",
	"Support",
	"CRM",
	"Bulk Transaction",
	"Communication",
	"Contacts",
	"Telephony",
	"Social",
	"Website",
]

# Các workspace công khai nên ẩn để màn hình gọn gàng.
# Người dùng SME chỉ cần workspace "Cửa hàng đơn giản".
HEAVY_WORKSPACES_TO_HIDE = [
	"Manufacturing",
	"Quality",
	"Assets",
	"Subcontracting",
	"Projects",
	"Support",
	"CRM",
]


def setup_vn_simple_ux(verbose: bool = False):
	"""Điểm vào chính: tạo Module Profile và ẩn các workspace nặng. Idempotent."""
	create_vn_module_profile()
	hide_heavy_workspaces()
	if verbose:
		frappe.msgprint("Đã thiết lập trải nghiệm đơn giản cho cửa hàng Việt Nam.")


def create_vn_module_profile():
	"""Tạo Module Profile ẩn các module nặng.

	Gán Module Profile này cho User (qua trường `module_profile`) để người dùng đó
	chỉ nhìn thấy các module cốt lõi. Module Profile là doctype lõi của Frappe.
	"""
	if frappe.db.exists("Module Profile", VN_MODULE_PROFILE):
		return frappe.get_doc("Module Profile", VN_MODULE_PROFILE)

	# Chỉ chặn các module thực sự tồn tại trên site này.
	existing_modules = set(frappe.get_all("Module Def", pluck="name"))
	block_modules = [
		{"module": m} for m in HEAVY_MODULES_TO_HIDE if m in existing_modules
	]

	doc = frappe.get_doc(
		{
			"doctype": "Module Profile",
			"module_profile_name": VN_MODULE_PROFILE,
			"block_modules": block_modules,
		}
	)
	doc.insert(ignore_permissions=True)
	return doc


def assign_module_profile_to_user(user: str):
	"""Gán Module Profile VN cho một User cụ thể. Idempotent."""
	if not frappe.db.exists("User", user):
		frappe.throw(f"Không tìm thấy người dùng: {user}")

	if not frappe.db.exists("Module Profile", VN_MODULE_PROFILE):
		create_vn_module_profile()

	current = frappe.db.get_value("User", user, "module_profile")
	if current == VN_MODULE_PROFILE:
		return

	user_doc = frappe.get_doc("User", user)
	user_doc.module_profile = VN_MODULE_PROFILE
	# Đồng bộ block_modules từ profile sang user (cơ chế chuẩn của Frappe).
	user_doc.save(ignore_permissions=True)


def hide_heavy_workspaces():
	"""Đặt `is_hidden = 1` cho các workspace nặng để giao diện gọn hơn. Idempotent."""
	for ws in HEAVY_WORKSPACES_TO_HIDE:
		if frappe.db.exists("Workspace", ws):
			if not frappe.db.get_value("Workspace", ws, "is_hidden"):
				frappe.db.set_value("Workspace", ws, "is_hidden", 1)


def reset_vn_simple_ux():
	"""Hoàn tác: hiện lại các workspace đã ẩn. Không xóa Module Profile.

	Dùng khi cần khôi phục giao diện đầy đủ.
	"""
	for ws in HEAVY_WORKSPACES_TO_HIDE:
		if frappe.db.exists("Workspace", ws):
			frappe.db.set_value("Workspace", ws, "is_hidden", 0)


# ---------------------------------------------------------------------------
# Đơn giản hóa Module Bán hàng (Hóa đơn bán hàng)
# ---------------------------------------------------------------------------

# Các nhóm (Section) gây nhiễu trên "Hóa đơn bán hàng" — ẩn cho người dùng SME/micro.
# Giữ lại 5 nhóm cốt lõi: Khách hàng, Mặt hàng, Thuế, Tổng tiền, Thanh toán.
SI_SECTIONS_TO_HIDE = [
	"customer_po_details",
	"address_and_contact",
	"currency_and_price_list",
	"pricing_rule_details",
	"packing_list",
	"time_sheet_list",
	"sec_tax_breakup",
	"loyalty_points_redemption",
	"advances_section",
	"payment_schedule_section",
	"section_break_88",
	"terms_section_break",
	"edit_printing_settings",
	"more_information",
	"more_info",
	"subscription_section",
	"accounting_dimensions_section",
	"shipping_address_section",
	"company_address_section",
	"write_off_section",
	"section_tax_withholding_entry",
	"base_totals_section",
	"additional_discount_section",
	"sales_team_section",
	"commission_section",
	"utm_analytics_section",
	"automation_section",
]

# Cột trên bảng mặt hàng cần ẩn để chỉ còn 4 cột: Tên hàng, SL, Đơn giá, Thành tiền.
SI_ITEM_COLUMNS_TO_HIDE = ["warehouse"]

# Các trường lẻ gây nhiễu (nằm trong nhóm vẫn giữ) — ẩn để còn ~7 ô cốt lõi:
# Khách hàng, Công ty, Ngày, Quét mã, Mặt hàng, Thuế (chọn template), Thanh toán.
SI_FIELDS_TO_HIDE = [
	"naming_series",
	"project",
	"is_pos",
	"pos_profile",
	"is_return",
	"cost_center",
	"posting_time",
	"set_posting_time",
	"due_date",
	"return_against",
	"update_billed_amount_in_sales_order",
	"update_stock",
	"shipping_rule",
	"tax_category",
	"taxes",
	"update_outstanding_for_self",
	"update_billed_amount_in_delivery_note",
	"is_debit_note",
	"apply_tds",
	"last_scanned_warehouse",
	"set_warehouse",
	"set_target_warehouse",
	"incoterm",
	"named_place",
	"use_company_roundoff_cost_center",
	"disable_rounded_total",
]


def _set_property(doctype, fieldname, prop, value, property_type="Check"):
	"""Tạo/cập nhật một Property Setter. Idempotent."""
	existing = frappe.db.exists(
		"Property Setter",
		{"doc_type": doctype, "field_name": fieldname, "property": prop},
	)
	if existing:
		frappe.db.set_value("Property Setter", existing, "value", value)
		return existing

	ps = frappe.get_doc(
		{
			"doctype": "Property Setter",
			"doctype_or_field": "DocField",
			"doc_type": doctype,
			"field_name": fieldname,
			"property": prop,
			"property_type": property_type,
			"value": value,
		}
	)
	ps.insert(ignore_permissions=True)
	return ps.name


def apply_vn_sales_simplification():
	"""Đơn giản hóa form "Hóa đơn bán hàng": ẩn ~27 nhóm nhiễu và rút bảng mặt hàng
	còn 4 cột. Dùng Property Setter nên an toàn, có thể hoàn tác bằng
	``reset_vn_sales_simplification()``. Idempotent."""
	for section in SI_SECTIONS_TO_HIDE:
		_set_property("Sales Invoice", section, "hidden", "1")

	for field in SI_FIELDS_TO_HIDE:
		_set_property("Sales Invoice", field, "hidden", "1")

	for col in SI_ITEM_COLUMNS_TO_HIDE:
		_set_property("Sales Invoice Item", col, "in_list_view", "0")

	frappe.clear_cache(doctype="Sales Invoice")


def reset_vn_sales_simplification():
	"""Hoàn tác đơn giản hóa Hóa đơn bán hàng: xóa các Property Setter đã tạo."""
	for section in SI_SECTIONS_TO_HIDE + SI_FIELDS_TO_HIDE:
		name = frappe.db.exists(
			"Property Setter",
			{"doc_type": "Sales Invoice", "field_name": section, "property": "hidden"},
		)
		if name:
			frappe.delete_doc("Property Setter", name, ignore_permissions=True)

	for col in SI_ITEM_COLUMNS_TO_HIDE:
		name = frappe.db.exists(
			"Property Setter",
			{"doc_type": "Sales Invoice Item", "field_name": col, "property": "in_list_view"},
		)
		if name:
			frappe.delete_doc("Property Setter", name, ignore_permissions=True)

	frappe.clear_cache(doctype="Sales Invoice")


# ---------------------------------------------------------------------------
# Mặc định thông minh + Quick Add khách hàng + Thông báo lỗi tiếng Việt
# ---------------------------------------------------------------------------

VN_SI_CLIENT_SCRIPT = "VN - Hóa đơn bán hàng (thông báo tiếng Việt)"


def set_default_vat(company, rate="10%"):
	"""Đặt mẫu thuế GTGT đầu ra theo `rate` làm mặc định cho công ty, để hóa đơn mới
	tự áp thuế (người dùng không phải chọn). Idempotent."""
	template = frappe.db.get_value(
		"Sales Taxes and Charges Template",
		{"company": company, "title": ["like", f"%{rate}%"]},
		"name",
	)
	if not template:
		return None
	# Bỏ cờ mặc định ở các mẫu khác của công ty, rồi đặt mẫu này làm mặc định.
	for other in frappe.get_all(
		"Sales Taxes and Charges Template",
		filters={"company": company, "is_default": 1},
		pluck="name",
	):
		if other != template:
			frappe.db.set_value("Sales Taxes and Charges Template", other, "is_default", 0)
	frappe.db.set_value("Sales Taxes and Charges Template", template, "is_default", 1)
	return template


def setup_quick_add_customer():
	"""Cho phép thêm khách hàng nhanh chỉ với Tên + Số điện thoại. Idempotent.

	- Đặt mặc định Nhóm khách hàng / Khu vực trong Cài đặt Bán hàng (để không bắt nhập).
	- Đặt Loại khách hàng mặc định = "Individual".
	- Mở khóa `mobile_no` và đưa vào ô nhập nhanh.
	"""
	# Mặc định nhóm KH / khu vực để Quick Entry không hỏi.
	default_group = frappe.db.get_value("Selling Settings", None, "customer_group")
	if not default_group:
		root_group = frappe.db.get_value(
			"Customer Group", {"is_group": 1, "parent_customer_group": ["in", ["", None]]}, "name"
		)
		if root_group:
			frappe.db.set_value("Selling Settings", None, "customer_group", root_group)
	default_territory = frappe.db.get_value("Selling Settings", None, "territory")
	if not default_territory:
		root_territory = frappe.db.get_value(
			"Territory", {"is_group": 1, "parent_territory": ["in", ["", None]]}, "name"
		)
		if root_territory:
			frappe.db.set_value("Selling Settings", None, "territory", root_territory)

	# Loại khách hàng mặc định.
	_set_property("Customer", "customer_type", "default", "Individual", property_type="Data")
	# Đưa Số điện thoại vào ô nhập nhanh và cho phép sửa.
	_set_property("Customer", "mobile_no", "read_only", "0")
	_set_property("Customer", "mobile_no", "allow_in_quick_entry", "1", property_type="Check")
	_set_property("Customer", "customer_name", "allow_in_quick_entry", "1", property_type="Check")

	frappe.clear_cache(doctype="Customer")


def install_vn_friendly_errors():
	"""Tạo Client Script báo lỗi tiếng Việt thân thiện trên Hóa đơn bán hàng. Idempotent."""
	script = """
frappe.ui.form.on('Sales Invoice', {
	validate(frm) {
		if (!frm.doc.customer) {
			frappe.throw(__('Bạn chưa chọn khách hàng. Vui lòng chọn khách hàng trước khi lưu.'));
		}
		if (!frm.doc.items || !frm.doc.items.length) {
			frappe.throw(__('Hóa đơn chưa có mặt hàng nào. Vui lòng thêm ít nhất một mặt hàng.'));
		}
		let empty = (frm.doc.items || []).find(d => !d.item_code);
		if (empty) {
			frappe.throw(__('Có dòng hàng chưa chọn sản phẩm. Vui lòng chọn sản phẩm hoặc xóa dòng đó.'));
		}
	}
});
""".strip()

	if frappe.db.exists("Client Script", VN_SI_CLIENT_SCRIPT):
		doc = frappe.get_doc("Client Script", VN_SI_CLIENT_SCRIPT)
		doc.script = script
		doc.enabled = 1
		doc.save(ignore_permissions=True)
		return

	frappe.get_doc(
		{
			"doctype": "Client Script",
			"name": VN_SI_CLIENT_SCRIPT,
			"dt": "Sales Invoice",
			"view": "Form",
			"enabled": 1,
			"script": script,
		}
	).insert(ignore_permissions=True)


def apply_vn_sales_module(company=None):
	"""Áp dụng trọn gói tối ưu Module Bán hàng cho thị trường VN. Idempotent."""
	apply_vn_sales_simplification()
	setup_quick_add_customer()
	install_vn_friendly_errors()
	if company:
		set_default_vat(company, rate="10%")
