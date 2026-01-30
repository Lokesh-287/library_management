# Copyright (c) 2026, Praveenkumar Dhanasekar and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class LibraryMember(Document):
    def before_save(self):
        self.full_name=f'{self.first_name} {self.last_name or ""}'
    
    def before_insert(self):
        pass
    
    def after_insert(self):
        # self.send_mail()
        if frappe.db.exists("User",self.email):
            frappe.msgprint(f"{self.email} is already exist")
            return
        self.create_user()
        
        
    # def on_delete(self):
    #     if not frappe.db.exists("User",self.email):
    #         frappe.msgprint(f"{self.email} is not exist")
    #         return
    #     frappe.delete_doc("User",self.email,
    #     ignore_permissions=True)
    #     frappe.db.commit()
    def create_user(self):
        user=frappe.new_doc("User")
        user.email=self.email
        user.first_name=self.first_name
        user.last_name=self.last_name or ""
        user.send_welcome_email=0
        user.enabled=1
        user.insert()   
        user.add_roles("Library Member")
        user.send_welcome_mail_to_user()
        frappe.msgprint(f"user created and welcome mail send to {self.email} ")
        # self.db_set("user",user.name)

    def send_mail(self):
        desk_link=frappe.utils.get_url(
        f"/app/library-member/{self.name}"
    )
        frappe.sendmail(
            recipients=[self.email],
            subject="User id created",
            message=f"""
            Hi{self.full_name},<br><br>
            your Library Membership is created successfully <br><br>
            click below button to open your Library Member Profile:<br><br>
            <a href="{desk_link}"
           style="
            background:#2563eb;
            color:white;
            padding:10px 16px;
            text-decoration:none;
            border-radius:6px;
            display:inline-block;
           "
           target="_blank">
           View My Library Profile
        </a>

        <br><br>
        Thanks,<br>
        Library Team
            """
            )
        
