import frappe

def get_context(context):
    shop_name = frappe.form_dict.get("shop")
    if shop_name:
        context.shop = frappe.get_doc("Airport Shop", shop_name)
    else:
        frappe.local.flags.redirect_location = "/shops"
        raise frappe.Redirect
