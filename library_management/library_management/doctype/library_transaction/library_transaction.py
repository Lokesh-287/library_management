import frappe
from frappe.model.document import Document
from frappe.model.docstatus import DocStatus


class LibraryTransaction(Document):
    def before_submit(self):
        if self.type == "Issue":
            self.validate_membership()
            self.validate_issue()
            self.validate_maximum_limit()
            self.update_article_stock(-self.quantity)

        elif self.type == "Return":
            self.validate_return()
            self.update_article_stock(self.quantity)
            self.set_transaction_id()

    def set_transaction_id(self):
        transation_list=frappe.db.get_list(
            "Library Transaction",
            {
                "article":self.article,
                'library_member':self.library_member,
                "type": "Issue",
                'docstatus':1
            },
            ["name","transaction_id"]
        )
        issued_id=None
        for transaction in transation_list:
            if not transaction.get("transaction_id"):
                issued_id=transaction.get("name")
                break
        if(not issued_id):
            frappe.throw(f'{self.article} have not purchased by {self.library_member} you cant return this !')
        self.db_set("transaction_id",issued_id)
        frappe.db.set_value(
            "Library Transaction",
            issued_id,
            {
                "transaction_id":self.name,
            } 
        )
        return
    
    def update_article_stock(self, qty_change):
        article = frappe.get_doc("Article", self.article)
        # Update Quantity Available
        article.quantity_available = (article.quantity_available or 0) + qty_change
        # Update Quantity Issued 
        article.quantity_issued = (article.quantity_issued or 0) - qty_change
        # options: "Available" or "Not Available"
        if article.quantity_available <= 0:
            article.status = "Not Available"
        else:
            article.status = "Available"
        article.save()

    def validate_issue(self):
        
        article = frappe.get_doc("Article", self.article)
        if (self.quantity or 0) <= 0:
            frappe.throw("Quantity must be greater than zero.")
        if (article.quantity_available or 0) < self.quantity:
            frappe.throw(f"Insufficient stock for {article.article_name}. Available: {article.quantity_available}")
        transation_list=frappe.db.get_list(  
            "Library Transaction",
            {
                "article":self.article,
                "library_member":self.library_member,
                "type": "Issue",
                'docstatus':1
            },
            ["transaction_id"]
            
        )
        isExist=False
        for trans in transation_list:
            if(not trans.get("transaction_id")):
                isExist=True
                break

        if(isExist):
            frappe.throw(f'{self.article} is alreay is your hand you cant purchase the same book twise ')

    def validate_return(self):
        article = frappe.get_doc("Article", self.article)
        if (self.quantity or 0) <= 0:
            frappe.throw("Quantity must be greater than zero.")
            
        if (article.quantity_issued or 0) < self.quantity:
            frappe.throw(f"Cannot return {self.quantity} books. Only {article.quantity_issued} are currently issued.")
        
    def validate_maximum_limit(self):
        max_articles = frappe.db.get_single_value("Library Settings", "maximum_number_of_issued_articles")
        count = frappe.db.count(
            "Library Transaction",
            {
                "library_member": self.library_member,
                "type": "Issue",
                "docstatus": DocStatus.submitted(),
            },
            
        )
        if count >= max_articles:
            frappe.throw("Maximum limit reached for issuing articles")

    def validate_membership(self):
        # check if a valid membership exist for this library member
        valid_membership = frappe.db.exists(
            "Library Membership",
            {
                "library_member": self.library_member,
                "docstatus": DocStatus.submitted(),
                "from_date": ("<=", self.date),
                "to_date": (">=", self.date),
            },
        )
        if not valid_membership:
            frappe.throw("The member does not have a valid membership")
    
    def on_cancel(self):
        # 1. Reverse the Article Stock
        if self.type == "Issue":
            self.update_article_stock(self.quantity)
        elif self.type == "Return":
            self.update_article_stock(-self.quantity)
            
        # 2. Break the link between Transactions if it's a Return
        if self.type == "Return" and self.transaction_id:
            frappe.db.set_value(
                "Library Transaction", 
                self.transaction_id, 
                "transaction_id", 
                None
            )
    