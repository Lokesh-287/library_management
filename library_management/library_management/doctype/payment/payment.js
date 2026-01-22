
frappe.ui.form.on("Payment", {
	refresh(frm) {
        frm.add_custom_button('Add Transaction Payment',()=>{
            console.log("11111111");
            if(frm.is_new()){
                frappe.msgprint(__('Please save the Payment first'))
                return
            }
            
            // frappe.db.set_value('Library Membership',
            // frm.doc.member_id,
            // "payment_id",
            // frm.doc.name
            // ).then(()=>{
            //     frappe.msgprint(__('Transaction Payment Added Successfully'))
            //     frappe.set_route(
            //         "Form",
            //         "Library Membership",
            //         frm.doc.member_id
            //     )
            // })
            console.log("222222222");
            frappe.call(
                method='library_management.library_management.doctype.library_membership.library_membership.add_payment_to_membership',
                args={
                    payment_id:frm.doc.name,
                    membership_id:frm.doc.member_id
                }
            ).then(()=>{
                console.log("3333333333333");
                frappe.msgprint(__('Transaction Payment Added Successfully'))
                frappe.set_route(
                    "Form",
                    "Library Membership",
                    frm.doc.member_id
                )
            }) 
            console.log("4444444444");
            // frappe.call(
            //     method='library_management.library_management.doctype.library_membership.library_membership.membership_submit',
            //     args={
            //         membership_id:frm.doc.member_id
            //     }

            // )
            console.log("55555555555");
            
        })
	},
});
