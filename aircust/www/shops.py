import frappe

def get_context(context):
    # Fetch all shops from Airport Shop doctype
    context.shops = frappe.get_all(
        "Airport Shop",
        fields=[
            "name",
            "shop_name",
            "shop_number",
            "status",
            "area"
        ]
    )