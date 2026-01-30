// Copyright (c) 2026, Praveenkumar Dhanasekar and contributors
// For license information, please see license.txt

frappe.query_reports["Member Wise Transaction"] = {
	"filters": [
		{
			fieldname:"library_member",
			fieldtype:"Link",
			label:"Library Member",
			options:"Library Member"
		},{
			fieldname:"article",
			fieldtype:"Link",
			label:"Article",
			options:"Article"
		},{
			fieldname:"type",
			fieldtype:"Select",
			label:"Transaction Type",
			options:["","Issue","Return"]
		},{
            fieldname: "transaction_id",
            label: "Transaction Id",
            fieldtype: "Data",
            hidden: 1
}
	]
};
