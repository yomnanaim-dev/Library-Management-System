import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime, date

from operations.employee_operations import (
    get_all_employees,
    employee_email_exists,
    add_employee as db_add_employee,
    update_employee as db_update_employee,
    delete_employee as db_delete_employee
)


class EmployeesScreen:

    def __init__(self, parent):
        self.parent = parent
        self.selected_employee_id = None

        self.create_widgets()
        self.load_employees()

    def create_widgets(self):

        tk.Label(
            self.parent,
            text="Employees Management",
            font=("Arial", 22, "bold")
        ).pack(pady=15)

        search_frame = tk.Frame(self.parent)
        search_frame.pack(fill="x", padx=20, pady=10)

        tk.Label(
            search_frame,
            text="Search:"
        ).pack(side="left", padx=5)

        self.search_entry = tk.Entry(
            search_frame,
            width=30
        )
        self.search_entry.pack(side="left", padx=5)

        tk.Button(
            search_frame,
            text="Search",
            command=self.search_employees
        ).pack(side="left", padx=5)

        tk.Button(
            search_frame,
            text="Show All",
            command=self.load_employees
        ).pack(side="left", padx=5)

        columns = (
            "Employee ID",
            "Full Name",
            "Phone",
            "Email",
            "Job Title",
            "Hire Date"
        )

        self.employees_table = ttk.Treeview(
            self.parent,
            columns=columns,
            show="headings",
            height=12
        )

        for column in columns:
            self.employees_table.heading(
                column,
                text=column
            )

            self.employees_table.column(
                column,
                width=140,
                anchor="center"
            )

        self.employees_table.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

        self.employees_table.bind(
            "<<TreeviewSelect>>",
            self.select_employee
        )

        form_frame = tk.LabelFrame(
            self.parent,
            text="Employee Information",
            padx=15,
            pady=15
        )
        form_frame.pack(fill="x", padx=20, pady=10)

        tk.Label(
            form_frame,
            text="Full Name:"
        ).grid(row=0, column=0, padx=5, pady=8)

        self.name_entry = tk.Entry(
            form_frame,
            width=28
        )
        self.name_entry.grid(row=0, column=1, padx=5, pady=8)

        tk.Label(
            form_frame,
            text="Phone:"
        ).grid(row=0, column=2, padx=5, pady=8)

        self.phone_entry = tk.Entry(
            form_frame,
            width=28
        )
        self.phone_entry.grid(row=0, column=3, padx=5, pady=8)

        tk.Label(
            form_frame,
            text="Email:"
        ).grid(row=1, column=0, padx=5, pady=8)

        self.email_entry = tk.Entry(
            form_frame,
            width=28
        )
        self.email_entry.grid(row=1, column=1, padx=5, pady=8)

        tk.Label(
            form_frame,
            text="Job Title:"
        ).grid(row=1, column=2, padx=5, pady=8)

        self.job_title_entry = tk.Entry(
            form_frame,
            width=28
        )
        self.job_title_entry.grid(row=1, column=3, padx=5, pady=8)

        tk.Label(
            form_frame,
            text="Hire Date (YYYY-MM-DD):"
        ).grid(row=2, column=0, padx=5, pady=8)

        self.hire_date_entry = tk.Entry(
            form_frame,
            width=28
        )
        self.hire_date_entry.grid(row=2, column=1, padx=5, pady=8)

        self.hire_date_entry.insert(
            0,
            date.today().strftime("%Y-%m-%d")
        )

        buttons_frame = tk.Frame(self.parent)
        buttons_frame.pack(pady=15)

        tk.Button(
            buttons_frame,
            text="Add Employee",
            width=16,
            command=self.add_employee
        ).pack(side="left", padx=5)

        tk.Button(
            buttons_frame,
            text="Update Employee",
            width=16,
            command=self.update_employee
        ).pack(side="left", padx=5)

        tk.Button(
            buttons_frame,
            text="Delete Employee",
            width=16,
            command=self.delete_employee
        ).pack(side="left", padx=5)

        tk.Button(
            buttons_frame,
            text="Clear",
            width=16,
            command=self.clear_form
        ).pack(side="left", padx=5)

    def load_employees(self):

        try:
            employees = get_all_employees()
            self.display_employees(employees)

        except Exception as error:
            messagebox.showerror(
                "Database Error",
                f"Could not load employees:\n{error}"
            )

    def search_employees(self):

        search_text = self.search_entry.get().strip()

        try:
            employees = get_all_employees(search_text)
            self.display_employees(employees)

        except Exception as error:
            messagebox.showerror(
                "Database Error",
                f"Could not search employees:\n{error}"
            )

    def display_employees(self, employees):

        for item in self.employees_table.get_children():
            self.employees_table.delete(item)

        for employee in employees:

            hire_date = employee[5]

            if isinstance(hire_date, datetime):
                hire_date = hire_date.date()

            if isinstance(hire_date, date):
                hire_date = hire_date.isoformat()

            self.employees_table.insert(
                "",
                "end",
                values=(
                    employee[0],
                    employee[1],
                    employee[2],
                    employee[3],
                    employee[4],
                    hire_date
                )
            )

    def select_employee(self, event):

        selected = self.employees_table.selection()

        if not selected:
            return

        values = self.employees_table.item(
            selected[0],
            "values"
        )

        self.selected_employee_id = int(values[0])

        self.clear_entries()

        self.name_entry.insert(0, values[1])
        self.phone_entry.insert(0, values[2])
        self.email_entry.insert(0, values[3])
        self.job_title_entry.insert(0, values[4])
        self.hire_date_entry.insert(0, values[5])

    def validate_data(self):

        name = self.name_entry.get().strip()
        phone = self.phone_entry.get().strip()
        email = self.email_entry.get().strip()
        job_title = self.job_title_entry.get().strip()
        hire_date = self.hire_date_entry.get().strip()

        if not all([name, phone, email, job_title, hire_date]):
            messagebox.showwarning(
                "Missing Data",
                "Please fill in all employee fields."
            )
            return None

        if "@" not in email or "." not in email:
            messagebox.showwarning(
                "Invalid Email",
                "Please enter a valid email address."
            )
            return None

        try:
            datetime.strptime(hire_date, "%Y-%m-%d")
        except ValueError:
            messagebox.showwarning(
                "Invalid Date",
                "Hire date must use YYYY-MM-DD format."
            )
            return None

        try:
            if employee_email_exists(
                email,
                exclude_id=self.selected_employee_id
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

        return name, phone, email, job_title, hire_date

    def add_employee(self):

        data = self.validate_data()

        if data is None:
            return

        try:
            db_add_employee(*data)

            self.load_employees()
            self.clear_form()

            messagebox.showinfo(
                "Success",
                "Employee added successfully."
            )

        except Exception as error:
            messagebox.showerror(
                "Database Error",
                f"Could not add employee:\n{error}"
            )

    def update_employee(self):

        if self.selected_employee_id is None:
            messagebox.showwarning(
                "No Selection",
                "Please select an employee first."
            )
            return

        data = self.validate_data()

        if data is None:
            return

        try:
            db_update_employee(self.selected_employee_id, *data)

            self.load_employees()
            self.clear_form()

            messagebox.showinfo(
                "Success",
                "Employee updated successfully."
            )

        except Exception as error:
            messagebox.showerror(
                "Database Error",
                f"Could not update employee:\n{error}"
            )

    def delete_employee(self):

        if self.selected_employee_id is None:
            messagebox.showwarning(
                "No Selection",
                "Please select an employee first."
            )
            return

        confirm = messagebox.askyesno(
            "Confirm Delete",
            "Are you sure you want to delete this employee?"
        )

        if not confirm:
            return

        try:
            db_delete_employee(self.selected_employee_id)

            self.load_employees()
            self.clear_form()

            messagebox.showinfo(
                "Success",
                "Employee deleted successfully."
            )

        except Exception as error:
            messagebox.showerror(
                "Cannot Delete Employee",
                f"This employee may be linked to loan records.\n\n{error}"
            )

    def clear_entries(self):

        self.name_entry.delete(0, tk.END)
        self.phone_entry.delete(0, tk.END)
        self.email_entry.delete(0, tk.END)
        self.job_title_entry.delete(0, tk.END)
        self.hire_date_entry.delete(0, tk.END)

    def clear_form(self):

        self.selected_employee_id = None

        self.clear_entries()

        self.hire_date_entry.insert(
            0,
            date.today().strftime("%Y-%m-%d")
        )

        self.employees_table.selection_remove(
            self.employees_table.selection()
        )