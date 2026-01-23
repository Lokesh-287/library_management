// Copyright (c) 2026, Praveenkumar Dhanasekar and contributors
// For license information, please see license.txt

frappe.query_reports["Article Report"] = {
    'filters': [
        {
            fieldname:"status",
            label:"Status",
            fieldtype:"Select",
            options:["","Not Available","Available"]
        },{
            fieldname:"isbn",
            label:"ISBN",
            fieldtype:"Data"
        },{
            fieldname:"creation_date",
            label:"Creation Date",
            fieldtype:"Date"
        }
    ]
};