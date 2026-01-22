# Copyright (c) 2026, Praveenkumar Dhanasekar and contributors
# For license information, please see license.txt
import frappe

@frappe.whitelist()
def execute(filters=None):
	if not filters:
		filters={}
	conditions=[]
	values={}
	if filters.get("library_member"):
		conditions.append("lt.library_member = %(library_member)s")
		values["library_member"]=filters.get("library_member")
	if filters.get("article"):
		conditions.append("lt.article = %(article)s")
		values["article"]=filters.get("article")
	if filters.get("type"):
		conditions.append("lt.type = %(type)s")
		values["type"]=filters.get("type")
	where=""
	if conditions:
		where="AND "+" AND ".join(conditions)
		
	query=f"""
		select 
		lt.library_member,
		lm.full_name,
		lt.article,
		lt.type as transaction_type,
		lt.date as transaction_date
		from `tabLibrary Transaction` lt
		inner join `tabLibrary Member` lm on lt.library_member=lm.name
		WHERE lt.docstatus=1
		{where}
		order by lt.date desc
		"""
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
	data=frappe.db.sql(query,values,as_dict=True)
	print(data,"---------")
	return columns,data