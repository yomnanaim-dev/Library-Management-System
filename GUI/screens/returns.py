import tkinter as tk
from tkinter import ttk, messagebox

from operations.borrowing_operations import (
    get_all_borrowings,
    return_borrowing
)


class ReturnsScreen:

    def __init__(self, parent):
        self.parent = parent
        self.selected_loan_item_id = None

        self.create_widgets()
        self.load_borrowings()

    def create_widgets(self):
        tk.Label(
            self.parent,
            text="Book Returns Management",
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
            "Borrow Date",
            "Due Date",
            "Return Date",
            "Status"
        )

        self.returns_table = ttk.Treeview(
            self.parent,
            columns=columns,
            show="headings",
            height=12
        )

        for column in columns:
            self.returns_table.heading(
                column,
                text=column
            )

            self.returns_table.column(
                column,
                width=135,
                anchor="center"
            )

        self.returns_table.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

        self.returns_table.bind(
            "<<TreeviewSelect>>",
            self.select_borrowing
        )

        buttons_frame = tk.Frame(self.parent)
        buttons_frame.pack(pady=15)

        tk.Button(
            buttons_frame,
            text="Return Selected Book",
            width=22,
            command=self.return_book
        ).pack(side="left", padx=5)

        tk.Button(
            buttons_frame,
            text="Refresh",
            width=15,
            command=self.load_borrowings
        ).pack(side="left", padx=5)

        tk.Button(
            buttons_frame,
            text="Clear",
            width=15,
            command=self.clear_selection
        ).pack(side="left", padx=5)

    def load_borrowings(self):
        self.returns_table.delete(
            *self.returns_table.get_children()
        )

        try:
            borrowings = get_all_borrowings()

            for row in borrowings:
                (
                    loan_item_id,
                    loan_id,
                    member_name,
                    book_title,
                    employee_name,
                    loan_date,
                    due_date,
                    loan_status,
                    return_date
                ) = row

                status = (
                    "Returned"
                    if return_date is not None
                    else loan_status
                )

                self.returns_table.insert(
                    "",
                    "end",
                    iid=str(loan_item_id),
                    values=(
                        loan_id,
                        member_name,
                        book_title,
                        loan_date,
                        due_date,
                        return_date or "",
                        status
                    )
                )

            self.clear_selection()

        except Exception as error:
            messagebox.showerror(
                "Database Error",
                f"Could not load returns:\n{error}"
            )

    def search_borrowings(self):
        search_text = self.search_entry.get().strip().lower()

        self.returns_table.delete(
            *self.returns_table.get_children()
        )

        try:
            borrowings = get_all_borrowings(search_text)

            for row in borrowings:
                (
                    loan_item_id,
                    loan_id,
                    member_name,
                    book_title,
                    employee_name,
                    loan_date,
                    due_date,
                    loan_status,
                    return_date
                ) = row

                status = (
                    "Returned"
                    if return_date is not None
                    else loan_status
                )

                self.returns_table.insert(
                    "",
                    "end",
                    iid=str(loan_item_id),
                    values=(
                        loan_id,
                        member_name,
                        book_title,
                        loan_date,
                        due_date,
                        return_date or "",
                        status
                    )
                )

            self.clear_selection()

        except Exception as error:
            messagebox.showerror(
                "Database Error",
                f"Search failed:\n{error}"
            )

    def select_borrowing(self, event):
        selected = self.returns_table.selection()

        if not selected:
            self.selected_loan_item_id = None
            return

        self.selected_loan_item_id = int(selected[0])

    def return_book(self):
        if self.selected_loan_item_id is None:
            messagebox.showwarning(
                "No Selection",
                "Please select a borrowed book first."
            )
            return

        selected_item = self.returns_table.selection()

        if not selected_item:
            return

        values = self.returns_table.item(
            selected_item[0],
            "values"
        )

        return_date = values[5]
        status = values[6]

        if return_date or status == "Returned":
            messagebox.showwarning(
                "Already Returned",
                "This book has already been returned."
            )
            return

        if status != "OPEN":
            messagebox.showwarning(
                "Cannot Return",
                "Only open borrowings can be returned."
            )
            return

        confirm = messagebox.askyesno(
            "Confirm Return",
            "Are you sure you want to return this book?"
        )

        if not confirm:
            return

        try:
            fine = return_borrowing(
                self.selected_loan_item_id
            )

            self.load_borrowings()

            messagebox.showinfo(
                "Success",
                f"Book returned successfully.\nFine Amount: {fine or 0}"
            )

        except Exception as error:
            messagebox.showerror(
                "Return Error",
                f"Could not return book:\n{error}"
            )

    def clear_selection(self):
        self.selected_loan_item_id = None

        self.returns_table.selection_remove(
            self.returns_table.selection()
        )