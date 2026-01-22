
frappe.ui.form.on("Library Membership", {
	duration : function(frm){
        calculate_duration_from_date(frm);
    },
    from_date: function(frm){
        calculate_duration_from_date(frm);
    },
    refresh:function(frm){ 
    frm.add_custom_button('Make Payment',()=>{
        frappe.new_doc('Payment',{
            member_id:frm.doc.name
        });
    })
}  
});


function calculate_duration_from_date(frm){
    if(!frm.doc.from_date ||!frm.doc.duration){
        return;
    }
    let from_date=frm.doc.from_date
    let duration=frm.doc.duration

    let to_date = frappe.datetime.add_months(from_date, duration);
    frm.set_value("to_date",to_date)
    // enga ethu promis return panuthu so nama async function use panrom
    frappe.db.get_single_value("Library Settings","amount_per_month")
        .then(amount_per_month=>{
            if(amount_per_month){
                let total_fee_amount=amount_per_month*duration
                frm.set_value("total_fee_amount",total_fee_amount)
        }
    })
    
}
