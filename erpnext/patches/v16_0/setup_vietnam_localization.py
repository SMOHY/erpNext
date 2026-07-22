# Copyright (c) 2026, Frappe Technologies Pvt. Ltd. and Contributors
# License: GNU General Public License v3. See license.txt

import frappe

from erpnext.regional.vietnam.setup import setup_country_agnostic_masters


def execute():
	"""Install country-agnostic Vietnamese masters (UOMs, Item Groups, Modes of Payment).

	Company-specific masters (VAT tax templates, Mode of Payment account wiring) are
	intentionally NOT created here because they require a company; run
	``erpnext.regional.vietnam.setup.setup(company=...)`` per company for those.

	The setup functions are idempotent, so this patch is safe to re-run.
	"""
	try:
		setup_country_agnostic_masters()
	except Exception:
		# Never block a migration on optional localization masters.
		frappe.log_error(title="Vietnam localization setup failed")
