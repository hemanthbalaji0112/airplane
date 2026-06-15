# Copyright (c) 2026, Mohamed and contributors
# For license information, please see license.txt

import frappe
from frappe.website.website_generator import WebsiteGenerator


class AirplaneFlight(WebsiteGenerator):

    def on_update(self):
        # check if gate number changed
        if self.has_value_changed("gate_number"):
            self.update_ticket_gate_numbers()

    def update_ticket_gate_numbers(self):
        tickets = frappe.get_all(
            "Airplane Ticket",
            filters={"flight": self.name},
            pluck="name"
        )

        for ticket in tickets:
            frappe.enqueue(
                self._update_single_ticket,
                ticket=ticket,
                gate=self.gate_number
            )

    @staticmethod
    def _update_single_ticket(ticket, gate):
        frappe.db.set_value("Airplane Ticket", ticket, "gate_number", gate)