import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date, datetime

from operations.members_operations import (
    get_all_members,
    member_email_exists,
    add_member as db_add_member,
    update_member as db_update_member,
    delete_member as db_delete_member
)


class MembersScreen:

    def __init__(self, parent):
        self.parent = parent
        self.selected_member_id = None

        self.create_widgets()
        self.load_members()

    def create_widgets(self):

        tk.Label(
            self.parent,
            text="Members Management",
            font=("Arial", 22, "bold")
        ).pack(pady=15)

        search_frame = tk.Frame(self.parent)
        search_frame.pack(fill="x", padx=20, pady=10)

        tk.Label(search_frame, text="Search:").pack(side="left", padx=5)

        self.search_entry = tk.Entry(search_frame, width=30)
        self.search_entry.pack(side="left", padx=5)

        tk.Button(
            search_frame,
            text="Search",
            command=self.search_members
        ).pack(side="left", padx=5)

        tk.Button(
            search_frame,
            text="Show All",
            command=self.load_members
        ).pack(side="left", padx=5)

        columns = (
            "ID",
            "Full Name",
            "Email",
            "Phone",
            "Address",
            "Join Date",
            "Status"
        )

        self.members_table = ttk.Treeview(
            self.parent,
            columns=columns,
            show="headings",
            height=12
        )

        for column in columns:
            self.members_table.heading(column, text=column)
            self.members_table.column(
                column,
                width=130,
                anchor="center"
            )

        self.members_table.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

        self.members_table.bind(
            "<<TreeviewSelect>>",
            self.select_member
        )

        form_frame = tk.LabelFrame(
            self.parent,
            text="Member Information",
            padx=15,
            pady=15
        )
        form_frame.pack(fill="x", padx=20, pady=10)

        tk.Label(form_frame, text="Full Name:").grid(
            row=0, column=0, padx=5, pady=5
        )

        self.name_entry = tk.Entry(form_frame, width=22)
        self.name_entry.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(form_frame, text="Email:").grid(
            row=0, column=2, padx=5, pady=5
        )

        self.email_entry = tk.Entry(form_frame, width=22)
        self.email_entry.grid(row=0, column=3, padx=5, pady=5)

        tk.Label(form_frame, text="Phone:").grid(
            row=1, column=0, padx=5, pady=5
        )

        self.phone_entry = tk.Entry(form_frame, width=22)
        self.phone_entry.grid(row=1, column=1, padx=5, pady=5)

        tk.Label(form_frame, text="Address:").grid(
            row=1, column=2, padx=5, pady=5
        )

        self.address_entry = tk.Entry(form_frame, width=22)
        self.address_entry.grid(row=1, column=3, padx=5, pady=5)

        tk.Label(form_frame, text="Join Date:").grid(
            row=2, column=0, padx=5, pady=5
        )

        self.join_date_entry = tk.Entry(form_frame, width=22)
        self.join_date_entry.grid(row=2, column=1, padx=5, pady=5)
        self.join_date_entry.insert(0, date.today().isoformat())

        tk.Label(form_frame, text="Status:").grid(
            row=2, column=2, padx=5, pady=5
        )

        self.status_combo = ttk.Combobox(
            form_frame,
            values=["ACTIVE", "INACTIVE"],
            state="readonly",
            width=19
        )
        self.status_combo.grid(row=2, column=3, padx=5, pady=5)
        self.status_combo.set("ACTIVE")

        buttons_frame = tk.Frame(self.parent)
        buttons_frame.pack(pady=15)

        tk.Button(
            buttons_frame,
            text="Add Member",
            width=15,
            command=self.add_member
        ).pack(side="left", padx=5)

        tk.Button(
            buttons_frame,
            text="Update Member",
            width=15,
            command=self.update_member
        ).pack(side="left", padx=5)

        tk.Button(
            buttons_frame,
            text="Delete Member",
            width=15,
            command=self.delete_member
        ).pack(side="left", padx=5)

        tk.Button(
            buttons_frame,
            text="Clear",
            width=15,
            command=self.clear_form
        ).pack(side="left", padx=5)

    def load_members(self):

        try:
            members = get_all_members()
            self.display_members(members)

        except Exception as error:
            messagebox.showerror(
                "Database Error",
                f"Could not load members:\n{error}"
            )

    def search_members(self):

        search_text = self.search_entry.get().strip()

        try:
            members = get_all_members(search_text)
            self.display_members(members)

        except Exception as error:
            messagebox.showerror(
                "Database Error",
                f"Could not search members:\n{error}"
            )

    def display_members(self, members):

        for item in self.members_table.get_children():
            self.members_table.delete(item)

        for member in members:
            join_date = member[5]

            if isinstance(join_date, datetime):
                join_date = join_date.date()

            if isinstance(join_date, date):
                join_date = join_date.isoformat()

            self.members_table.insert(
                "",
                "end",
                values=(
                    member[0],
                    member[1],
                    member[2],
                    member[3],
                    member[4],
                    join_date,
                    member[6]
                )
            )

    def select_member(self, event):

        selected = self.members_table.selection()

        if not selected:
            return

        values = self.members_table.item(
            selected[0],
            "values"
        )

        self.selected_member_id = int(values[0])

        self.clear_entries()

        self.name_entry.insert(0, values[1])
        self.email_entry.insert(0, values[2])
        self.phone_entry.insert(0, values[3])
        self.address_entry.insert(0, values[4])
        self.join_date_entry.insert(0, values[5])
        self.status_combo.set(values[6])

    def validate_data(self):

        name = self.name_entry.get().strip()
        email = self.email_entry.get().strip()
        phone = self.phone_entry.get().strip()
        address = self.address_entry.get().strip()
        join_date = self.join_date_entry.get().strip()
        status = self.status_combo.get().strip()

        if not all([
            name,
            email,
            phone,
            address,
            join_date,
            status
        ]):
            messagebox.showwarning(
                "Missing Data",
                "Please fill in all fields."
            )
            return None

        if "@" not in email or "." not in email:
            messagebox.showerror(
                "Invalid Email",
                "Please enter a valid email address."
            )
            return None

        try:
            datetime.strptime(join_date, "%Y-%m-%d")
        except ValueError:
            messagebox.showerror(
                "Invalid Date",
                "Join Date must be in YYYY-MM-DD format."
            )
            return None

        if status not in ["ACTIVE", "INACTIVE"]:
            messagebox.showerror(
                "Invalid Status",
                "Please select a valid member status."
            )
            return None

        try:
            if member_email_exists(
                email,
                exclude_id=self.selected_member_id
            ):
                messagebox.showerror(
                    "Duplicate Email",
                    "This email is already registered."
                )
                return None

        except Exception as error:
            messagebox.showerror(
                "Database Error",
                f"Could not validate email:\n{error}"
            )
            return None

        return name, email, phone, address, join_date, status

    def add_member(self):

        data = self.validate_data()

        if data is None:
            return

        try:
            db_add_member(*data)

            self.load_members()
            self.clear_form()

            messagebox.showinfo(
                "Success",
                "Member added successfully."
            )

        except Exception as error:
            messagebox.showerror(
                "Database Error",
                f"Could not add member:\n{error}"
            )

    def update_member(self):

        if self.selected_member_id is None:
            messagebox.showwarning(
                "No Selection",
                "Please select a member first."
            )
            return

        data = self.validate_data()

        if data is None:
            return

        try:
            db_update_member(self.selected_member_id, *data)

            self.load_members()
            self.clear_form()

            messagebox.showinfo(
                "Success",
                "Member updated successfully."
            )

        except Exception as error:
            messagebox.showerror(
                "Database Error",
                f"Could not update member:\n{error}"
            )

    def delete_member(self):

        if self.selected_member_id is None:
            messagebox.showwarning(
                "No Selection",
                "Please select a member first."
            )
            return

        confirm = messagebox.askyesno(
            "Confirm Delete",
            "Are you sure you want to delete this member?"
        )

        if not confirm:
            return

        try:
            db_delete_member(self.selected_member_id)

            self.load_members()
            self.clear_form()

            messagebox.showinfo(
                "Success",
                "Member deleted successfully."
            )

        except Exception as error:
            messagebox.showerror(
                "Cannot Delete Member",
                f"This member may have loan records.\n\n{error}"
            )

    def clear_entries(self):

        self.name_entry.delete(0, tk.END)
        self.email_entry.delete(0, tk.END)
        self.phone_entry.delete(0, tk.END)
        self.address_entry.delete(0, tk.END)
        self.join_date_entry.delete(0, tk.END)

    def clear_form(self):

        self.selected_member_id = None
        self.clear_entries()

        self.join_date_entry.insert(0, date.today().isoformat())
        self.status_combo.set("ACTIVE")

        self.members_table.selection_remove(
            self.members_table.selection()
        )