# Copyright (c) 2026, Praveenkumar Dhanasekar and contributors
# For license information, please see license.txt
import frappe
from library_management.library_management.api.member_transaction import get_member_transaction
@frappe.whitelist()
def execute(filters=None):
	columns = [
        {
            "label": "Library Member",
            "fieldname": "library_member",
            "fieldtype": "Link",
            "options": "Library Member",
            "width": 180,
        },
        {
            "label": "Full Name",
            "fieldname": "full_name",
            "fieldtype": "Data",
            "width": 180,
        },
        {
            "label": "Article",
            "fieldname": "article",
            "fieldtype": "Link",
            "options": "Article",
            "width": 180,
        },
        {
            "label": "Transaction Type",
            "fieldname": "transaction_type",
            "fieldtype": "Data",
            "width": 120,
        },
        {
            "label": "Transaction Date",
            "fieldname": "transaction_date",
            "fieldtype": "Date",
            "width": 130,
        },
    ]
	data=get_member_transaction(filters)
	print(data,"---------")
	return columns,data