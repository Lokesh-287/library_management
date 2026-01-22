// Copyright (c) 2026, Praveenkumar Dhanasekar and contributors
// For license information, please see license.txt

frappe.ui.form.on("Library Transaction", {
	refresh(frm) {
        if(frm.doc.type==='Issue'){
       debugger
   frappe.call(
    {
    method:'library_management.library_management.report.member_wise_transaction.member_wise_transaction.execute',
    args:{
        
        filter:{
            library_member:frm.doc.name
        }
    },
    callback:function(r){
        let data=r.message[1]
        console.log(data)
    }
}
   )}
        
	},
});
