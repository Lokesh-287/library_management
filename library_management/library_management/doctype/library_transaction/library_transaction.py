import frappe
from frappe.model.document import Document
from frappe.model.docstatus import DocStatus


class LibraryTransaction(Document):
    def before_submit(self):
        if self.type == "Issue":
            self.validate_membership()
            self.validate_issue()
            self.validate_maximum_limit()
            #issue use panra nala - la send panrom atha anga add panra apo kami aagikim
            # self.update_stock_quantity(-self.quantity)

        elif self.type == "Return":
            self.validate_return()
            # self.update_stock_quantity(self.quantity)

    # def update_stock_quantity(self,quantity):
    #     article=frappe.get_doc("Article",self.article)
    #     #update issue 
    #     article.no_of_books_avaliable=(article.no_of_books_avaliable or 0)+quantity

    #     #update avaliable
    #     article.no_of_books_issued= ( article.no_of_books_issued or 0 )- quantity
    #     if article.no_of_books_avaliable <= 0 :
    #         article.status="Issued"
    #     else:
    #         article.status="Available"
    #     article.save()

    def validate_issue(self):
        
        article = frappe.get_doc("Article", self.article)
        if self.quantity<=0:
            frappe.throw("Number of books must be greater than zero")
        if article.total_books_quantity < self.quantity :
            frappe.throw(f'{article.article_name} has only {article.total_books_avaliable} books ')

    def validate_return(self):
        article = frappe.get_doc("Article", self.article)
        if self.quantity <=0:
            frappe.throw("No of books should greater than Zero")
        # if article.no_of_books_issued < self.quantity:
        #     frappe.throw(f"Only {article.total_books_avaliable} copies of {article.article_name}")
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
        
    # def on_cancel(self):
    #     if self.type=="Issue":
    #         self.update_stock_quantity(self.quantity)
    #     elif self.type=="Return":
    #         self.update_stock_quantity(-self.quantity)

