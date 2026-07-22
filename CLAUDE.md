# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

ERPNext is an **app for the [Frappe Framework](https://github.com/frappe/frappe)**, not a standalone program. It cannot run on its own. In development it lives inside a `frappe-bench` workspace at `frappe-bench/apps/erpnext`, alongside the `frappe` app and one or more *sites* (databases). All commands run through the `bench` CLI from the bench root, targeting a site. Frappe provides the ORM, REST API, auth, background jobs, the Desk UI, and the DocType metadata system; ERPNext provides the business domain (accounting, stock, manufacturing, etc.) on top of it.

Stack: Python `>=3.14`, Frappe `>=17`, MariaDB (primary) or Postgres, Redis, Node/Yarn for assets.

## Commands

All `bench` commands run from the bench root (`~/frappe-bench`), **not** this repo dir. `<site>` is your dev site (e.g. `erpnext.localhost`).

```sh
bench start                                   # run all dev processes (web, workers, watch)
bench --site <site> migrate                   # apply schema changes + run patches (patches.txt)
bench build --app erpnext                      # build JS/CSS bundles
bench --site <site> console                   # interactive Python shell with frappe loaded
bench --site <site> clear-cache
```

Tests (Frappe's unittest-based runner; site needs `allow_tests` enabled):

```sh
bench --site <site> set-config allow_tests true
bench --site <site> run-tests --app erpnext                                   # whole app
bench --site <site> run-tests --module erpnext.accounts.doctype.sales_invoice.test_sales_invoice
bench --site <site> run-tests --doctype "Sales Invoice"
bench --site <site> run-tests --module <...> --test test_some_specific_method # single test
```

Add `--lightmode` to skip slow test-record setup (this is what CI uses).

Lint / format (enforced via pre-commit; install with `pre-commit install`):

```sh
ruff check . && ruff format .   # Python: tabs, line length 110, double quotes
pre-commit run --all-files       # ruff + eslint + prettier + misc hooks
```

Semgrep correctness rules also run in CI (`semgrep/test-correctness.yml` plus the external frappe semgrep-rules repo).

## Architecture

**Modules → DocTypes.** `erpnext/modules.txt` lists the top-level business modules (Accounts, Stock, Selling, Buying, Manufacturing, Subcontracting, Assets, etc.). Each module dir contains `doctype/`, `report/`, `page/`, `workspace/`, `dashboard_chart/`, and so on.

**A DocType is the core unit.** Each lives in `<module>/doctype/<snake_name>/` and bundles:
- `<name>.json` — schema/metadata (fields, permissions, child tables). The source of truth for data shape; edited via the Desk UI or by hand, applied with `bench migrate`.
- `<name>.py` — the server-side controller class. Business logic lives in lifecycle hooks: `validate`, `before_save`, `on_submit`, `on_cancel`, `on_update`, etc.
- `<name>.js` — client-side form script (form events, custom buttons).
- `test_<name>.py` + `test_records.json` — tests and fixtures.

**Controller inheritance hierarchy** (the shared transaction logic for all buying/selling/stock documents lives here, in `erpnext/controllers/`):

```
frappe.model.document.Document
  └─ TransactionBase (erpnext/utilities/transaction_base.py)
       └─ AccountsController (controllers/accounts_controller.py)   # taxes, GL entries, currency, party
            ├─ SellingController   # Sales Order, Sales Invoice, Delivery Note, Quotation
            ├─ BuyingController    # Purchase Order, Purchase Invoice, Purchase Receipt
            ├─ StockController     # stock ledger / inventory movements
            └─ SubcontractingController
```

When changing cross-document behavior (e.g. how taxes total, how GL/stock ledger entries post), the change usually belongs in one of these base controllers, not in an individual DocType. `taxes_and_totals.py`, `status_updater.py`, and `queries.py` are shared helpers used across controllers.

**`erpnext/hooks.py` is the central wiring file.** It registers everything Frappe needs to discover: `doc_events` (signals on other apps' doctypes), scheduled jobs, fixtures, website routes, overridden whitelisted methods, jinja methods, boot session, dashboards. If behavior fires "automatically" and you can't find where, check `hooks.py`.

**Services pattern (newer code).** Larger controllers are being decomposed — e.g. `accounts/doctype/sales_invoice/services/` holds `pos.py`, `inter_company.py`, `loyalty.py`, `status.py`, etc., imported into the thin controller. Prefer adding new self-contained logic as a service module rather than growing the controller file.

**`regional/`** holds country-specific tax/compliance logic (India GST, UAE VAT, etc.), dispatched dynamically based on company country. Many controllers call regional overrides.

## Migrations & data changes

Schema/data migrations are **patches**: a Python module under `erpnext/patches/` referenced by a line in `erpnext/patches.txt`. They run once per site on `bench migrate`, in file order. To change existing data or backfill a new field, add a patch — never assume a migration ran inline. The `[pre]`/`[post]` sections in `patches.txt` control ordering relative to schema sync.

## Conventions

- Python is **tab-indented** with double quotes (enforced by `ruff format`); don't "fix" tabs to spaces.
- Never commit directly to `develop` (the default branch) — pre-commit blocks it. Commits follow Conventional Commits (`feat:`, `fix:`, `ci:` …), enforced by commitlint.
- DocType names are Title Case ("Sales Invoice"); their dirs/files are snake_case (`sales_invoice`). Field names are snake_case.
- Use `frappe`'s utilities (`frappe.utils.flt`, `cint`, `get_link_to_form`, `_()` for translation) rather than reimplementing — see existing imports for the idiom.
- Money/quantity math uses `flt()` with precision, not raw floats, to avoid rounding drift in ledgers.
