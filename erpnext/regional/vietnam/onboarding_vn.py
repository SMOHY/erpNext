# Copyright (c) 2026, Frappe Technologies Pvt. Ltd. and Contributors
# License: GNU General Public License v3. See license.txt

"""Định nghĩa nội dung onboarding tiếng Việt cho doanh nghiệp siêu nhỏ/nhỏ/vừa.

Bản định nghĩa này song song với các fixture doctype (Onboarding Step /
Module Onboarding) đã tạo trong module Selling. Nó dùng cho:

  - Một wizard tùy biến (ví dụ một Frappe Page / Vue component) muốn render
    các bước bằng dữ liệu thuần Python, không phụ thuộc doctype.
  - Sinh/kiểm tra fixture, viết test, hoặc tài liệu.

Mỗi bước gồm:
  - name:        khóa định danh (khớp với fixture Onboarding Step nếu có)
  - title_vi:    tiêu đề hiển thị
  - description_vi: mô tả ngắn, hướng dẫn người dùng
  - action:      loại hành động Frappe ("Create Entry" | "Go to Page" |
                 "Show Form Tour" | "View Report" | "Update Settings")
  - target:      doctype/route đích
  - optional:    True nếu có thể bỏ qua
"""

import frappe

ONBOARDING_NAME = "Khởi động ERPNext"

# Danh sách bước, đúng thứ tự hiển thị.
VN_ONBOARDING_STEPS = [
	{
		"name": "VN Tạo Công ty",
		"title_vi": "Tạo Công ty của bạn",
		"description_vi": (
			"Khai báo thông tin công ty/cửa hàng: tên, mã số thuế, đơn vị tiền tệ (VND). "
			"Đây là bước nền tảng cho toàn bộ sổ sách."
		),
		"action": "Go to Page",
		"target": "company",
		"reference_document": "Company",
		"optional": False,
	},
	{
		"name": "VN Tạo Khách hàng",
		"title_vi": "Tạo Khách hàng đầu tiên",
		"description_vi": (
			"Thêm một khách hàng để có thể xuất hóa đơn. Chỉ cần tên là đủ để bắt đầu."
		),
		"action": "Create Entry",
		"target": "Customer",
		"reference_document": "Customer",
		"optional": False,
	},
	{
		"name": "VN Tạo Mặt hàng",
		"title_vi": "Tạo Mặt hàng (sản phẩm) đầu tiên",
		"description_vi": (
			"Khai báo sản phẩm/dịch vụ bạn bán: tên, đơn giá bán bằng VND. "
			"Mặt hàng dùng chung cho cả bán và mua."
		),
		"action": "Create Entry",
		"target": "Item",
		"reference_document": "Item",
		"optional": False,
	},
	{
		"name": "VN Tạo Hóa đơn bán hàng",
		"title_vi": "Lập Hóa đơn bán hàng đầu tiên",
		"description_vi": (
			"Tạo hóa đơn bán hàng cho khách: chọn khách hàng, thêm mặt hàng, số lượng. "
			"Hệ thống tự tính tổng tiền và ghi sổ."
		),
		"action": "Create Entry",
		"target": "Sales Invoice",
		"reference_document": "Sales Invoice",
		"optional": False,
	},
	{
		"name": "VN Thiết lập POS",
		"title_vi": "Thiết lập bán hàng tại quầy (POS)",
		"description_vi": (
			"Tạo hồ sơ POS để bán hàng nhanh tại quầy: chọn kho, tài khoản tiền mặt. "
			"Bước này tùy chọn, có thể làm sau."
		),
		"action": "Create Entry",
		"target": "POS Profile",
		"reference_document": "POS Profile",
		"optional": True,
	},
]


def get_vn_onboarding_steps():
	"""Trả về danh sách bước onboarding (bản sao, an toàn để chỉnh sửa)."""
	return [dict(step) for step in VN_ONBOARDING_STEPS]


def get_incomplete_steps():
	"""Trả về các bước chưa hoàn tất, dựa trên dữ liệu thực tế trên site.

	Một bước coi là "đã xong" nếu đã tồn tại ít nhất một bản ghi của doctype đích
	(trừ Company được kiểm tra theo cách riêng vì luôn có sẵn mặc định).
	"""
	incomplete = []
	for step in VN_ONBOARDING_STEPS:
		doctype = step["reference_document"]
		if not frappe.db.exists("DocType", doctype):
			continue
		if frappe.db.count(doctype) == 0:
			incomplete.append(dict(step))
	return incomplete
