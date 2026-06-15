# Copyright (c) 2026, Mohamed and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class AirplaneTicket(Document):

	def validate(self):
		self.check_capacity_limit()
		self.remove_duplicate_add_ons()
		self.calculate_total_amount()

	# 🚨 NEW FUNCTION ADDED
	def check_capacity_limit(self):

		# Get linked Airplane Flight
		flight = frappe.get_doc("Airplane Flight", self.flight)

		# Get Airplane linked to flight
		airplane = frappe.get_doc("Airplane", flight.airplane)

		# Count tickets already booked for this flight
		ticket_count = frappe.db.count(
			"Airplane Ticket",
			{"flight": self.flight}
		)

		# Capacity check
		if ticket_count >= airplane.capacity:
			frappe.throw(
				f"Cannot book ticket. Flight capacity ({airplane.capacity}) is full."
			)

	def remove_duplicate_add_ons(self):
		seen = set()
		unique_add_ons = []
		for add_on in self.add_on:
			if add_on.item not in seen:
				seen.add(add_on.item)
				unique_add_ons.append(add_on)
		self.add_on = unique_add_ons

	def calculate_total_amount(self):
		total = self.get("flight_price") or 0
		for add_on in self.add_on:
			total += add_on.amount or 0
		self.total_amount = total