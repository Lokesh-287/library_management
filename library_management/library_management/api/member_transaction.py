import frappe

@frappe.whitelist()
def get_member_transaction(filters=None):

    if not filters:
        filters = {}

    conditions = []
    values = {}

    if filters.get("library_member"):
        conditions.append("lt.library_member = %(library_member)s")
        values["library_member"] = filters["library_member"]

    if filters.get("article"):
        conditions.append("lt.article = %(article)s")
        values["article"] = filters["article"]

    if filters.get("type"):
        conditions.append("lt.type = %(type)s")
        values["type"] = filters["type"]
    if filters.get("transaction_id") == "not_set":
        conditions.append("lt.transaction_id IS NULL")

    where = ""
    if conditions:
        where = " AND " + " AND ".join(conditions)

    query = f"""
        SELECT 
            lt.library_member,
            lm.full_name,
            lt.article,
            lt.type AS transaction_type,
            lt.date AS transaction_date
        FROM `tabLibrary Transaction` lt
        INNER JOIN `tabLibrary Member` lm 
            ON lt.library_member = lm.name
        WHERE lt.docstatus = 1
        {where}
        ORDER BY lt.date DESC
    """

    data = frappe.db.sql(query, values, as_dict=True)
    return data
@frappe.whitelist()
def get_issued_books(member_id):
    return frappe.db.get_list(
        "Library Transaction",
        {
            "type":"Issue",
            "library_member":member_id,
            "transaction_id":["is","not set"],
            "docstatus":1
        },
        [
            "article",
            "date"
        ],
        order_by="date desc"
    )
