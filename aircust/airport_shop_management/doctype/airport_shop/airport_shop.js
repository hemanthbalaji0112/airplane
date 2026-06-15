frappe.ui.form.on("Airport Shop", {
    refresh(frm) {
        frm.set_query("shop_type", function () {
            return {
                filters: [
                    ["Shop Type", "enabled", "=", 1]
                ]
            };
        });
    }
});