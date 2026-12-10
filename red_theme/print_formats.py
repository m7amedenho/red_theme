import json
from pathlib import Path

import frappe


def install_print_formats():
	"""Add the bundled editable formats when their document types are available."""
	templates = json.loads(Path(__file__).with_suffix(".json").read_text(encoding="utf-8"))
	for template in templates:
		if not frappe.db.exists("DocType", template["doc_type"]):
			continue
		if not frappe.db.exists("Print Format", template["name"]):
			frappe.get_doc(template).insert(ignore_permissions=True, ignore_if_duplicate=True)


def install_after_erpnext(app):
	if app == "erpnext":
		install_print_formats()
