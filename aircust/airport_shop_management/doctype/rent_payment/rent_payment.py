import frappe

class RentPayment(frappe.model.document.Document):
    def after_insert(self):
        frappe.db.set_value(
            "Rent Contract",
            self.airport_shop,
            "status",
            "Active"
        )