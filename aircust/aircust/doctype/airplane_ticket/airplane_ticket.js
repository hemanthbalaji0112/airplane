// Copyright (c) 2026, Mohamed and contributors
// For license information, please see license.txt

frappe.ui.form.on('Airplane Ticket', {
    refresh: function (frm) {

        frm.add_custom_button('Assign Seat', function () {

            let d = new frappe.ui.Dialog({
                title: 'Assign Seat',
                fields: [
                    {
                        label: 'Seat Number',
                        fieldname: 'seat',
                        fieldtype: 'Data'
                    }
                ],
                primary_action_label: 'Set Seat',
                primary_action(values) {

                    frm.set_value('seat', values.seat);
                    frm.refresh_field('seat');

                    d.hide();
                }
            });

            d.show();

        });

    }
});