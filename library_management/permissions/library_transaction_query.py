import frappe
def library_transaction_query(user):
    if user =="Administrator":
        return ""
    roles=frappe.get_roles(user)
    if "System Manager" in roles or "Librarian" in roles :
        return""
    if "Library Member" in roles :
        member_id=frappe.db.get_value("Library Member",{"email":user},"name")
        if not member_id:
            return "1=0"
        return f"`tabLibrary Transaction`.library_member='{member_id}'"
    return "1=0"

