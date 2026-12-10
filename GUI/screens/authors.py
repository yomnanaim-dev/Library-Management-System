import tkinter as tk
from tkinter import ttk, messagebox

from operations.authors_operations import (
    get_all_authors,
    author_exists,
    add_author as db_add_author,
    update_author as db_update_author,
    delete_author as db_delete_author
)


class AuthorsScreen:

    def __init__(self, parent):
        self.parent = parent
        self.selected_author_id = None

        self.create_widgets()
        self.load_authors()

    def create_widgets(self):

        tk.Label(
            self.parent,
            text="Authors Management",
            font=("Arial", 22, "bold")
        ).pack(pady=15)

        search_frame = tk.Frame(self.parent)
        search_frame.pack(fill="x", padx=20, pady=10)

        tk.Label(search_frame, text="Search:").pack(
            side="left", padx=5
        )

        self.search_entry = tk.Entry(
            search_frame,
            width=30
        )
        self.search_entry.pack(side="left", padx=5)

        tk.Button(
            search_frame,
            text="Search",
            command=self.search_authors
        ).pack(side="left", padx=5)

        tk.Button(
            search_frame,
            text="Show All",
            command=self.load_authors
        ).pack(side="left", padx=5)

        columns = ("ID", "Author Name", "Country")

        self.authors_table = ttk.Treeview(
            self.parent,
            columns=columns,
            show="headings",
            height=12
        )

        for column in columns:
            self.authors_table.heading(
                column,
                text=column
            )
            self.authors_table.column(
                column,
                width=200,
                anchor="center"
            )

        self.authors_table.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

        self.authors_table.bind(
            "<<TreeviewSelect>>",
            self.select_author
        )

        form_frame = tk.LabelFrame(
            self.parent,
            text="Author Information",
            padx=15,
            pady=15
        )
        form_frame.pack(fill="x", padx=20, pady=10)

        tk.Label(
            form_frame,
            text="Author Name:"
        ).grid(row=0, column=0, padx=5, pady=5)

        self.name_entry = tk.Entry(
            form_frame,
            width=30
        )
        self.name_entry.grid(
            row=0, column=1, padx=5, pady=5
        )

        tk.Label(
            form_frame,
            text="Country:"
        ).grid(row=0, column=2, padx=5, pady=5)

        self.country_entry = tk.Entry(
            form_frame,
            width=30
        )
        self.country_entry.grid(
            row=0, column=3, padx=5, pady=5
        )

        buttons_frame = tk.Frame(self.parent)
        buttons_frame.pack(pady=15)

        tk.Button(
            buttons_frame,
            text="Add Author",
            width=15,
            command=self.add_author
        ).pack(side="left", padx=5)

        tk.Button(
            buttons_frame,
            text="Update Author",
            width=15,
            command=self.update_author
        ).pack(side="left", padx=5)

        tk.Button(
            buttons_frame,
            text="Delete Author",
            width=15,
            command=self.delete_author
        ).pack(side="left", padx=5)

        tk.Button(
            buttons_frame,
            text="Clear",
            width=15,
            command=self.clear_form
        ).pack(side="left", padx=5)

    def load_authors(self):

        try:
            authors = get_all_authors()
            self.display_authors(authors)

        except Exception as error:
            messagebox.showerror(
                "Database Error",
                f"Could not load authors:\n{error}"
            )

    def search_authors(self):

        search_text = self.search_entry.get().strip()

        try:
            authors = get_all_authors(search_text)
            self.display_authors(authors)

        except Exception as error:
            messagebox.showerror(
                "Database Error",
                f"Could not search authors:\n{error}"
            )

    def display_authors(self, authors):

        for item in self.authors_table.get_children():
            self.authors_table.delete(item)

        for author in authors:
            self.authors_table.insert(
                "",
                "end",
                values=(
                    author[0],
                    author[1],
                    author[2] or ""
                )
            )

    def select_author(self, event):

        selected = self.authors_table.selection()

        if not selected:
            return

        values = self.authors_table.item(
            selected[0],
            "values"
        )

        self.selected_author_id = int(values[0])

        self.clear_entries()

        self.name_entry.insert(0, values[1])
        self.country_entry.insert(0, values[2])

    def validate_data(self):

        name = self.name_entry.get().strip()
        country = self.country_entry.get().strip()

        if not name or not country:
            messagebox.showwarning(
                "Missing Data",
                "Please fill in all fields."
            )
            return None

        try:
            if author_exists(name, self.selected_author_id):
                messagebox.showerror(
                    "Duplicate Author",
                    "This author already exists."
                )
                return None

        except Exception as error:
            messagebox.showerror(
                "Database Error",
                f"Could not validate author:\n{error}"
            )
            return None

        return name, country

    def add_author(self):

        data = self.validate_data()

        if data is None:
            return

        name, country = data

        try:
            db_add_author(name, country)

            self.load_authors()
            self.clear_form()

            messagebox.showinfo(
                "Success",
                "Author added successfully."
            )

        except Exception as error:
            messagebox.showerror(
                "Error",
                f"Could not add author:\n{error}"
            )

    def update_author(self):

        if self.selected_author_id is None:
            messagebox.showwarning(
                "No Selection",
                "Please select an author first."
            )
            return

        data = self.validate_data()

        if data is None:
            return

        name, country = data

        try:
            db_update_author(
                self.selected_author_id,
                name,
                country
            )

            self.load_authors()
            self.clear_form()

            messagebox.showinfo(
                "Success",
                "Author updated successfully."
            )

        except Exception as error:
            messagebox.showerror(
                "Error",
                f"Could not update author:\n{error}"
            )

    def delete_author(self):

        if self.selected_author_id is None:
            messagebox.showwarning(
                "No Selection",
                "Please select an author first."
            )
            return

        confirm = messagebox.askyesno(
            "Confirm Delete",
            "Are you sure you want to delete this author?"
        )

        if not confirm:
            return

        try:
            db_delete_author(self.selected_author_id)

            self.load_authors()
            self.clear_form()

            messagebox.showinfo(
                "Success",
                "Author deleted successfully."
            )

        except Exception as error:
            messagebox.showerror(
                "Cannot Delete",
                "Could not delete this author.\n"
                "The author may be linked to one or more books.\n\n"
                f"Details: {error}"
            )

    def clear_entries(self):

        self.name_entry.delete(0, tk.END)
        self.country_entry.delete(0, tk.END)

    def clear_form(self):

        self.selected_author_id = None
        self.clear_entries()

        self.authors_table.selection_remove(
            self.authors_table.selection()
        )