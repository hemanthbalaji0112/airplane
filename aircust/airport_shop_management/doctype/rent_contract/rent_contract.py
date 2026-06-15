# Copyright (c) 2026, Mohamed and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document

class RentContract(Document):
    pass


@frappe.whitelist()
def send_rent_reminders():
    settings = frappe.get_single("Airport Shop Settings")
    if not settings.enable_rent_reminder:
        return

    contracts = frappe.get_all(
        "Rent Contract",
        filters={"status": "Active"},
        fields=["name", "tenant", "monthly_rent"]
    )

    for c in contracts:
        tenant = frappe.get_doc("Shop Tenant", c.tenant)

        frappe.sendmail(
            recipients=[tenant.email],
            subject="Rent Reminder",
            message=f"Your rent of {c.monthly_rent} is due. Please pay at your earliest convenience."
        )
