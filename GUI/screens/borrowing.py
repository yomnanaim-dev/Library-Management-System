import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date, datetime

from operations.borrowing_operations import (
    get_active_members,
    get_available_books,
    get_all_employees,
    get_all_borrowings,
    add_borrowing,
    cancel_borrowing,
    return_borrowing
)


class BorrowingScreen:

    def __init__(self, parent):
        self.parent = parent
        self.selected_loan_id = None
        self.selected_loan_item_id = None
        self.selected_return_date = None

        self.create_widgets()
        self.refresh_all()

    def create_widgets(self):
        tk.Label(
            self.parent,
            text="Borrowing Management",
            font=("Arial", 22, "bold")
        ).pack(pady=15)

        search_frame = tk.Frame(self.parent)
        search_frame.pack(fill="x", padx=20, pady=10)

        tk.Label(search_frame, text="Search:").pack(
            side="left", padx=5
        )

        self.search_entry = tk.Entry(search_frame, width=30)
        self.search_entry.pack(side="left", padx=5)

        tk.Button(
            search_frame,
            text="Search",
            command=self.search_borrowings
        ).pack(side="left", padx=5)

        tk.Button(
            search_frame,
            text="Show All",
            command=self.load_borrowings
        ).pack(side="left", padx=5)

        columns = (
            "Loan ID",
            "Member",
            "Book",
            "Employee",
            "Borrow Date",
            "Due Date",
            "Status"
        )

        self.borrowing_table = ttk.Treeview(
            self.parent,
            columns=columns,
            show="headings",
            height=10
        )

        for column in columns:
            self.borrowing_table.heading(column, text=column)
            self.borrowing_table.column(
                column,
                width=125,
                anchor="center"
            )

        self.borrowing_table.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

        self.borrowing_table.bind(
            "<<TreeviewSelect>>",
            self.select_borrowing
        )

        form_frame = tk.LabelFrame(
            self.parent,
            text="New Borrowing",
            padx=15,
            pady=15
        )
        form_frame.pack(fill="x", padx=20, pady=10)

        tk.Label(form_frame, text="Member:").grid(
            row=0, column=0, padx=5, pady=8
        )

        self.member_combo = ttk.Combobox(
            form_frame,
            width=25,
            state="readonly"
        )
        self.member_combo.grid(
            row=0, column=1, padx=5, pady=8
        )

        tk.Label(form_frame, text="Book:").grid(
            row=0, column=2, padx=5, pady=8
        )

        self.book_combo = ttk.Combobox(
            form_frame,
            width=25,
            state="readonly"
        )
        self.book_combo.grid(
            row=0, column=3, padx=5, pady=8
        )

        tk.Label(form_frame, text="Employee:").grid(
            row=1, column=0, padx=5, pady=8
        )

        self.employee_combo = ttk.Combobox(
            form_frame,
            width=25,
            state="readonly"
        )
        self.employee_combo.grid(
            row=1, column=1, padx=5, pady=8
        )

        tk.Label(form_frame, text="Borrow Date:").grid(
            row=1, column=2, padx=5, pady=8
        )

        self.borrow_date_entry = tk.Entry(
            form_frame,
            width=28
        )
        self.borrow_date_entry.grid(
            row=1, column=3, padx=5, pady=8
        )

        self.borrow_date_entry.insert(
            0, date.today().strftime("%Y-%m-%d")
        )
        self.borrow_date_entry.config(state="readonly")

        tk.Label(form_frame, text="Due Date:").grid(
            row=2, column=0, padx=5, pady=8
        )

        self.due_date_entry = tk.Entry(
            form_frame,
            width=28
        )
        self.due_date_entry.grid(
            row=2, column=1, padx=5, pady=8
        )

        buttons_frame = tk.Frame(self.parent)
        buttons_frame.pack(pady=15)

        tk.Button(
            buttons_frame,
            text="New Borrowing",
            width=18,
            command=self.add_borrowing
        ).pack(side="left", padx=5)

        tk.Button(
            buttons_frame,
            text="Cancel Borrowing",
            width=18,
            command=self.cancel_borrowing
        ).pack(side="left", padx=5)

        tk.Button(
            buttons_frame,
            text="Return Borrowing",
            width=18,
            command=self.return_selected_borrowing
        ).pack(side="left", padx=5)

        tk.Button(
            buttons_frame,
            text="Refresh",
            width=15,
            command=self.refresh_all
        ).pack(side="left", padx=5)

        tk.Button(
            buttons_frame,
            text="Clear",
            width=15,
            command=self.clear_form
        ).pack(side="left", padx=5)

    def refresh_dropdowns(self):
        members = get_active_members()
        books = get_available_books()
        employees = get_all_employees()

        self.member_ids = {}
        self.book_ids = {}
        self.employee_ids = {}

        member_values = []
        for member_id, full_name in members:
            value = f"{member_id} - {full_name}"
            member_values.append(value)
            self.member_ids[value] = member_id

        book_values = []
        for book_id, title in books:
            value = f"{book_id} - {title}"
            book_values.append(value)
            self.book_ids[value] = book_id

        employee_values = []
        for employee_id, full_name in employees:
            value = f"{employee_id} - {full_name}"
            employee_values.append(value)
            self.employee_ids[value] = employee_id

        self.member_combo["values"] = member_values
        self.book_combo["values"] = book_values
        self.employee_combo["values"] = employee_values

    def get_selected_id(self, combo, id_dictionary):
        value = combo.get().strip()
        return id_dictionary.get(value)

    def display_borrowings(self, borrowings):
        for item in self.borrowing_table.get_children():
            self.borrowing_table.delete(item)

        for row in borrowings:
            (
                loan_item_id,
                loan_id,
                member,
                book,
                employee,
                borrow_date,
                due_date,
                status,
                return_date
            ) = row

            if isinstance(borrow_date, (datetime, date)):
                borrow_date = borrow_date.strftime("%Y-%m-%d")

            if isinstance(due_date, (datetime, date)):
                due_date = due_date.strftime("%Y-%m-%d")

            self.borrowing_table.insert(
                "",
                "end",
                iid=str(loan_item_id),
                values=(
                    loan_id,
                    member,
                    book,
                    employee,
                    borrow_date,
                    due_date,
                    status
                )
            )

    def load_borrowings(self):
        try:
            borrowings = get_all_borrowings()
            self.display_borrowings(borrowings)

        except Exception as error:
            messagebox.showerror(
                "Database Error",
                f"Could not load borrowings:\n{error}"
            )

    def search_borrowings(self):
        search_text = self.search_entry.get().strip()

        try:
            borrowings = get_all_borrowings(search_text)
            self.display_borrowings(borrowings)

        except Exception as error:
            messagebox.showerror(
                "Database Error",
                f"Search failed:\n{error}"
            )

    def validate_dates(self):
        due_date = self.due_date_entry.get().strip()

        try:
            due = datetime.strptime(
                due_date, "%Y-%m-%d"
            ).date()

        except ValueError:
            messagebox.showerror(
                "Invalid Date",
                "Please enter the due date in YYYY-MM-DD format."
            )
            return None

        if due < date.today():
            messagebox.showerror(
                "Invalid Date",
                "Due date cannot be before today's date."
            )
            return None

        return due_date

    def add_borrowing(self):
        member_id = self.get_selected_id(
            self.member_combo, self.member_ids
        )

        book_id = self.get_selected_id(
            self.book_combo, self.book_ids
        )

        employee_id = self.get_selected_id(
            self.employee_combo, self.employee_ids
        )

        if not member_id or not book_id or not employee_id:
            messagebox.showwarning(
                "Missing Data",
                "Please select a member, book, and employee."
            )
            return

        due_date = self.validate_dates()

        if due_date is None:
            return

        try:
            add_borrowing(
                member_id,
                employee_id,
                book_id,
                due_date
            )

            self.refresh_all()

            messagebox.showinfo(
                "Success",
                "Borrowing created successfully."
            )

        except Exception as error:
            messagebox.showerror(
                "Borrowing Error",
                f"Could not create borrowing:\n{error}"
            )
            self.refresh_all()

    def select_borrowing(self, event):
        selected = self.borrowing_table.selection()

        if not selected:
            return

        self.selected_loan_item_id = int(selected[0])

        values = self.borrowing_table.item(
            selected[0], "values"
        )

        self.selected_loan_id = int(values[0])

        try:
            row = next(
                row for row in get_all_borrowings()
                if row[0] == self.selected_loan_item_id
            )
            self.selected_return_date = row[8]

        except (StopIteration, Exception):
            self.selected_return_date = None

    def cancel_borrowing(self):
        if self.selected_loan_id is None:
            messagebox.showwarning(
                "No Selection",
                "Please select a borrowing first."
            )
            return

        confirm = messagebox.askyesno(
            "Confirm Cancellation",
            "Are you sure you want to cancel this borrowing?"
        )

        if not confirm:
            return

        try:
            cancel_borrowing(self.selected_loan_id)

            self.refresh_all()

            messagebox.showinfo(
                "Success",
                "Borrowing cancelled successfully."
            )

        except Exception as error:
            messagebox.showerror(
                "Cancellation Error",
                str(error)
            )
            self.refresh_all()

    def return_selected_borrowing(self):
        if self.selected_loan_item_id is None:
            messagebox.showwarning(
                "No Selection",
                "Please select a borrowing first."
            )
            return

        try:
            selected_row = next(
                row for row in get_all_borrowings()
                if row[0] == self.selected_loan_item_id
            )

            loan_status = selected_row[7]
            return_date = selected_row[8]

            if loan_status != "OPEN":
                messagebox.showwarning(
                    "Cannot Return",
                    "This borrowing is not open."
                )
                return

            if return_date is not None:
                messagebox.showwarning(
                    "Already Returned",
                    "This book has already been returned."
                )
                return

            confirm = messagebox.askyesno(
                "Confirm Return",
                "Are you sure you want to return this book?"
            )

            if not confirm:
                return

            fine = return_borrowing(
                self.selected_loan_item_id
            )

            self.refresh_all()

            messagebox.showinfo(
                "Return Successful",
                f"Book returned successfully.\nFine Amount: {fine}"
            )

        except Exception as error:
            messagebox.showerror(
                "Return Error",
                str(error)
            )
            self.refresh_all()

    def refresh_all(self):
        try:
            self.refresh_dropdowns()
            self.load_borrowings()
            self.clear_form()

        except Exception as error:
            messagebox.showerror(
                "Database Error",
                f"Could not refresh screen:\n{error}"
            )

    def clear_form(self):
        self.selected_loan_id = None
        self.selected_loan_item_id = None
        self.selected_return_date = None

        self.member_combo.set("")
        self.book_combo.set("")
        self.employee_combo.set("")

        self.borrow_date_entry.config(state="normal")
        self.borrow_date_entry.delete(0, tk.END)
        self.borrow_date_entry.insert(
            0, date.today().strftime("%Y-%m-%d")
        )
        self.borrow_date_entry.config(state="readonly")

        self.due_date_entry.delete(0, tk.END)

        self.borrowing_table.selection_remove(
            self.borrowing_table.selection()
        )