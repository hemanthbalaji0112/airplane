# Copyright (c) 2026, Mohamed and contributors
# For license information, please see license.txt

import frappe
from frappe import _


def execute(filters=None):
	columns = get_columns()
	data = get_data()

	total_revenue = sum(row["revenue"] for row in data)

	chart = {
		"data": {
			"labels": [row["airline"] for row in data],
			"datasets": [
				{
					"values": [row["revenue"] for row in data]
				}
			]
		},
		"type": "donut"
	}

	report_summary = [
		{
			"value": total_revenue,
			"label": "Total Revenue",
			"datatype": "Currency"
		}
	]

	return columns, data, None, chart, report_summary


def get_columns():
	return [
		{
			"label": _("Airline"),
			"fieldname": "airline",
			"fieldtype": "Link",
			"options": "Airline",
			"width": 250,
		},
		{
			"label": _("Revenue"),
			"fieldname": "revenue",
			"fieldtype": "Currency",
			"width": 200,
		},
	]


def get_data():
	data = []

	airlines = frappe.get_all(
		"Airline",
		fields=["name"]
	)

	for airline in airlines:
		revenue = 0

		airplanes = frappe.get_all(
			"Airplane",
			filters={"airline": airline.name},
			fields=["name"]
		)

		for airplane in airplanes:
			flights = frappe.get_all(
				"Airplane Flight",
				filters={"airplane": airplane.name},
				fields=["name"]
			)

			for flight in flights:
				tickets = frappe.get_all(
					"Airplane Ticket",
					filters={
						"flight": flight.name,
						"docstatus": 1
					},
					fields=["total_amount"]
				)

				for ticket in tickets:
					revenue += ticket.total_amount or 0

		data.append({
			"airline": airline.name,
			"revenue": revenue
		})

	return data 	