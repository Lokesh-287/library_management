# Copyright (c) 2026, Praveenkumar Dhanasekar and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document

class Article(Document):
    def before_save(self):
        self.initialize_quantities()
        if self.creation_date < self.c_date:#now()
            frappe.throw("Error bro !")
        if not self.isbn.isdigit() or len(self.isbn)!=10:
            frappe.throw("Invalide ISBN number")
        
        
    def initialize_quantities(self):
        if self.is_new():
            if not self.quantity_available:
                self.quantity_available = self.total_quantity
            
            if not self.quantity_issued:
                self.quantity_issued = 0

            