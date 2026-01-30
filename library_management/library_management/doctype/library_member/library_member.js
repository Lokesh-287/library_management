// Copyright (c) 2026, Praveenkumar Dhanasekar and contributors
// For license information, please see license.txt

// frappe.ui.form.on("Library Member", {
// 	refresh(frm) {

// 	},
// });
frappe.ui.form.on('Library Member', {
    refresh: function(frm) {
    frm.add_custom_button('Create Membership', () => {
    frappe.new_doc('Library Membership', {
    library_member: frm.doc.name
    })
    })
    frm.add_custom_button('Create Transaction', () => {
    frappe.new_doc('Library Transaction', {
    library_member: frm.doc.name
    })
    })
    frm.add_custom_button('Issued_books',()=>{
        dialog_box(frm.doc.name)
    })
    frm.add_custom_button("Issued_book_report",()=>{
        frappe.set_route("query-report","Member Wise Transaction",{
            library_member:frm.doc.name,
            type:"Issue",
            transaction_id:"not_set"
        })
    })
    }
    
    
   });
   function dialog_box(member_id){
        frappe.call(
            {
                method:"library_management.library_management.api.member_transaction.get_issued_books",
                args:{member_id:member_id},
                callback:function(r){
                    if(r.message ){
                        show_dialog(r.message)
                    }else{
                        frappe.msgprint("No issued books found for this member !")
                    }
                }
            },
            
        )
    }
    function show_dialog(data){
        let html = `
         <table class="table table-bordered">
             <thead>
                <tr>
                     <th>Article</th>
                     <th>Issue Date</th>
                </tr>
             </thead>
            <tbody>
     `;

     data.forEach(row=>{
        html+=`
        <tr>
        <td>${row.article}</td>
        <td>${row.date}</td>
        </tr>
        `;
     });
     html += `
             </tbody>
         </table>
     `;
    let d = new frappe.ui.Dialog({
        title: "Issued Books",
        fields: [
            {
                fieldtype: "HTML",
                fieldname: "issued_books",
                options: html
            }
        ],
        size: "large"
    });

    d.show();
    
    }   