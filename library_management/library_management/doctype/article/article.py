# Copyright (c) 2026, Praveenkumar Dhanasekar and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document

class Article(Document):
    # def before_save(self):
    #     if not self.no_of_books_avaliable and not self.no_of_books_issued:
    #         self.no_of_books_avaliable = self.total_books_quantity
    #         self.no_of_books_issued = 0
    def before_save(self):
        if self.creation_date < self.c_date:#now()
            frappe.throw("Error bro !")
        if not self.isbn.isdigit() or len(self.isbn)!=10:
            frappe.throw("Invalide ISBN number")
            