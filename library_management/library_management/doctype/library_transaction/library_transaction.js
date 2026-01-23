// // Copyright (c) 2026, Praveenkumar Dhanasekar and contributors
// // For license information, please see license.txt

frappe.ui.form.on("Library Transaction", {
    type:function(frm){
        let type=frm.doc.type
        if(type=="Return"){
            frm.set_value('is_returned',1)
        }
    },
	refresh(frm) {
          
	},
});
