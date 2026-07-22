# Copyright (c) 2026, Frappe Technologies Pvt. Ltd. and Contributors
# License: GNU General Public License v3. See license.txt

"""Vietnam localization setup helpers.

Reusable, idempotent setup routines for Vietnamese micro/small/medium businesses
(siêu nhỏ / nhỏ / vừa). Every ``make_*`` function is safe to run multiple times:
it checks ``frappe.db.exists`` before creating anything.

Two kinds of masters are handled here:

* Country-agnostic masters that do not need a company: UOMs, Item Groups,
  Modes of Payment. These are run by the localization patch.
* Company-specific masters: VAT tax accounts + Sales/Purchase/Item Tax Templates
  and Mode of Payment account wiring. These take a ``company`` argument and are
  meant to be run per company (e.g. from the setup wizard or a console call).
"""

import frappe
from frappe import _
from frappe.utils import flt

# Reuse the battle-tested account/template builders from the setup wizard so the
# created records match exactly what ERPNext produces for other countries.
from erpnext.setup.setup_wizard.operations.taxes_setup import (
	get_or_create_account,
	make_item_tax_template,
	make_taxes_and_charges_template,
)

# ---------------------------------------------------------------------------
# Static data
# ---------------------------------------------------------------------------

# VAT (Thuế GTGT) rates relevant to VN SMEs. "KCT" = không chịu thuế (not subject
# to VAT). 8% is the temporarily reduced rate frequently used in recent years.
VAT_RATES = [
	{"key": "0", "rate": 0.0, "label": "0%"},
	{"key": "5", "rate": 5.0, "label": "5%"},
	{"key": "8", "rate": 8.0, "label": "8%"},
	{"key": "10", "rate": 10.0, "label": "10%"},
	{"key": "kct", "rate": 0.0, "label": "KCT", "not_subject": True},
]

# (mode_of_payment_name, type) — type is one of Cash / Bank / General / Phone
MODES_OF_PAYMENT = [
	("Tiền mặt", "Cash"),
	("Chuyển khoản", "Bank"),
	("VietQR", "Bank"),
	("MoMo", "Bank"),
	("ZaloPay", "Bank"),
]

# Common Vietnamese units of measure. ``must_be_whole_number`` marks discrete units.
UOMS = [
	{"uom_name": "Cái", "must_be_whole_number": 1},
	{"uom_name": "Bộ", "must_be_whole_number": 1},
	{"uom_name": "Chiếc", "must_be_whole_number": 1},
	{"uom_name": "Thùng", "must_be_whole_number": 1},
	{"uom_name": "Hộp", "must_be_whole_number": 1},
	{"uom_name": "Lít", "must_be_whole_number": 0},
	{"uom_name": "Kg", "must_be_whole_number": 0},
	{"uom_name": "Gói", "must_be_whole_number": 1},
	{"uom_name": "Cuộn", "must_be_whole_number": 1},
	{"uom_name": "Đôi", "must_be_whole_number": 1},
]

# Item groups created directly under the root ("All Item Groups").
ITEM_GROUPS = [
	"Hàng hóa",
	"Thành phẩm",
	"Nguyên vật liệu",
	"Dịch vụ",
	"Vật tư tiêu hao",
]


# ---------------------------------------------------------------------------
# Entry points
# ---------------------------------------------------------------------------


def setup(company=None, patch=True):
	"""Run the full Vietnam localization setup.

	Country-agnostic masters always run. Company-specific masters (tax templates
	and Mode of Payment wiring) run only when a ``company`` is supplied.
	"""
	make_modes_of_payment()
	make_uoms()
	make_item_groups()

	if company:
		make_vat_tax_templates(company)
		setup_company_defaults(company)


def setup_country_agnostic_masters():
	"""Create only the masters that do not depend on a company.

	Used by the localization patch so it can run once per site regardless of
	how many companies exist.
	"""
	make_modes_of_payment()
	make_uoms()
	make_item_groups()


# ---------------------------------------------------------------------------
# Modes of Payment
# ---------------------------------------------------------------------------


def make_modes_of_payment(company=None):
	"""Create Vietnamese Modes of Payment. Idempotent.

	If ``company`` is given, also wires the default accounts via
	:func:`setup_company_defaults`.
	"""
	for mode_name, mode_type in MODES_OF_PAYMENT:
		if not frappe.db.exists("Mode of Payment", mode_name):
			frappe.get_doc(
				{
					"doctype": "Mode of Payment",
					"mode_of_payment": mode_name,
					"type": mode_type,
					"enabled": 1,
				}
			).insert(ignore_permissions=True)

	if company:
		setup_company_defaults(company)


# ---------------------------------------------------------------------------
# UOMs
# ---------------------------------------------------------------------------


def make_uoms():
	"""Create Vietnamese UOMs. Skips any UOM that already exists."""
	for uom in UOMS:
		if frappe.db.exists("UOM", uom["uom_name"]):
			continue

		doc = frappe.new_doc("UOM")
		doc.uom_name = uom["uom_name"]
		doc.must_be_whole_number = uom.get("must_be_whole_number", 0)
		doc.insert(ignore_permissions=True)


# ---------------------------------------------------------------------------
# Item Groups
# ---------------------------------------------------------------------------


def make_item_groups():
	"""Create Vietnamese Item Groups under the root group. Idempotent."""
	# Look up the actual root dynamically instead of assuming the English default
	# name ("All Item Groups"), since the root may have been renamed (e.g. localized
	# to "Tất cả nhóm hàng").
	root = frappe.db.get_value("Item Group", {"is_group": 1, "parent_item_group": ["in", ["", None]]}, "name")
	if not root:
		# Root not yet bootstrapped (no company/setup wizard run); nothing to attach to.
		return

	for group_name in ITEM_GROUPS:
		if frappe.db.exists("Item Group", group_name):
			continue

		frappe.get_doc(
			{
				"doctype": "Item Group",
				"item_group_name": group_name,
				"parent_item_group": root,
				"is_group": 0,
			}
		).insert(ignore_permissions=True)


# ---------------------------------------------------------------------------
# VAT tax accounts + templates
# ---------------------------------------------------------------------------


def make_vat_tax_templates(company):
	"""Create VAT (Thuế GTGT) tax accounts and templates for ``company``.

	For each VAT rate this creates:

	* an output VAT account (Thuế GTGT đầu ra) + a Sales Taxes and Charges Template
	* an input VAT account (Thuế GTGT đầu vào) + a Purchase Taxes and Charges Template
	* an Item Tax Template binding both accounts at the given rate

	All builders check for existing records first, so this is idempotent.
	"""
	if not company or not frappe.db.exists("Company", company):
		frappe.throw(_("Company {0} does not exist. Vietnam tax setup aborted.").format(company))

	for vat in VAT_RATES:
		rate = flt(vat["rate"])
		label = vat["label"]
		not_subject = vat.get("not_subject")

		# Account names are kept company-agnostic; ERPNext appends the company
		# abbreviation automatically on insert.
		output_account_name = f"VAT đầu ra {label}"
		input_account_name = f"VAT đầu vào {label}"

		# Sales template (output VAT / thuế GTGT đầu ra)
		make_taxes_and_charges_template(
			company,
			"Sales Taxes and Charges Template",
			{
				"title": f"GTGT đầu ra {label}",
				"taxes": [
					{
						"account_head": {
							"account_name": output_account_name,
							"tax_rate": rate,
							"root_type": "Liability",
						},
						"description": _("Thuế GTGT đầu ra") + f" {label}",
						"rate": rate,
					}
				],
			},
		)

		# Purchase template (input VAT / thuế GTGT đầu vào). Recoverable input VAT
		# is an asset (Thuế GTGT được khấu trừ).
		make_taxes_and_charges_template(
			company,
			"Purchase Taxes and Charges Template",
			{
				"title": f"GTGT đầu vào {label}",
				"taxes": [
					{
						"account_head": {
							"account_name": input_account_name,
							"tax_rate": rate,
							"root_type": "Asset",
						},
						"description": _("Thuế GTGT đầu vào") + f" {label}",
						"rate": rate,
					}
				],
			},
		)

		# Item Tax Template — binds both the output and input accounts at this rate.
		output_account = get_or_create_account(
			company,
			{"account_name": output_account_name, "tax_rate": rate, "root_type": "Liability"},
		)
		input_account = get_or_create_account(
			company,
			{"account_name": input_account_name, "tax_rate": rate, "root_type": "Asset"},
		)

		make_item_tax_template(
			company,
			{
				"title": f"GTGT {label}" if not not_subject else f"GTGT {label} (Không chịu thuế)",
				"taxes": [
					{"tax_type": output_account.name, "tax_rate": rate},
					{"tax_type": input_account.name, "tax_rate": rate},
				],
			},
		)


# ---------------------------------------------------------------------------
# Company defaults
# ---------------------------------------------------------------------------


def setup_company_defaults(company):
	"""Wire Mode of Payment accounts for ``company``. Idempotent.

	Tiền mặt -> company default cash account.
	Chuyển khoản / VietQR -> company default bank account (a bank-type account).

	Modes that have no resolvable account (e.g. no bank account configured) are
	skipped silently so the call never errors.
	"""
	if not company or not frappe.db.exists("Company", company):
		return

	cash_account = frappe.db.get_value("Company", company, "default_cash_account")
	bank_account = frappe.db.get_value("Company", company, "default_bank_account")

	if not bank_account:
		# Fall back to the first non-group Bank account for the company.
		bank_account = frappe.db.get_value(
			"Account",
			{"company": company, "account_type": "Bank", "is_group": 0},
			"name",
		)

	mode_account_map = {
		"Tiền mặt": cash_account,
		"Chuyển khoản": bank_account,
		"VietQR": bank_account,
		"MoMo": bank_account,
		"ZaloPay": bank_account,
	}

	for mode_name, account in mode_account_map.items():
		if not account:
			continue
		if not frappe.db.exists("Mode of Payment", mode_name):
			continue
		_set_mode_of_payment_account(mode_name, company, account)


def _set_mode_of_payment_account(mode_name, company, account):
	"""Add a company account row to a Mode of Payment if not already present."""
	if frappe.db.exists("Mode of Payment Account", {"parent": mode_name, "company": company}):
		return

	doc = frappe.get_doc("Mode of Payment", mode_name)
	doc.append("accounts", {"company": company, "default_account": account})
	doc.save(ignore_permissions=True)
