import tkinter as tk
from tkinter import ttk, messagebox

from operations.categories_operations import (
    get_all_categories,
    category_exists,
    add_category as db_add_category,
    update_category as db_update_category,
    delete_category as db_delete_category
)


class CategoriesScreen:

    def __init__(self, parent):
        self.parent = parent
        self.selected_category_id = None

        self.create_widgets()
        self.load_categories()

    def create_widgets(self):

        tk.Label(
            self.parent,
            text="Categories Management",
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
            command=self.search_categories
        ).pack(side="left", padx=5)

        tk.Button(
            search_frame,
            text="Show All",
            command=self.load_categories
        ).pack(side="left", padx=5)

        columns = (
            "Category ID",
            "Category Name",
            "Description"
        )

        self.categories_table = ttk.Treeview(
            self.parent,
            columns=columns,
            show="headings",
            height=12
        )

        for column in columns:
            self.categories_table.heading(
                column,
                text=column
            )

        self.categories_table.column(
            "Category ID",
            width=120,
            anchor="center"
        )

        self.categories_table.column(
            "Category Name",
            width=200,
            anchor="center"
        )

        self.categories_table.column(
            "Description",
            width=400,
            anchor="center"
        )

        self.categories_table.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

        self.categories_table.bind(
            "<<TreeviewSelect>>",
            self.select_category
        )

        form_frame = tk.LabelFrame(
            self.parent,
            text="Category Information",
            padx=15,
            pady=15
        )
        form_frame.pack(fill="x", padx=20, pady=10)

        tk.Label(
            form_frame,
            text="Category Name:"
        ).grid(row=0, column=0, padx=5, pady=5)

        self.name_entry = tk.Entry(
            form_frame,
            width=35
        )
        self.name_entry.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(
            form_frame,
            text="Description:"
        ).grid(row=1, column=0, padx=5, pady=5)

        self.description_entry = tk.Entry(
            form_frame,
            width=35
        )
        self.description_entry.grid(
            row=1,
            column=1,
            padx=5,
            pady=5
        )

        buttons_frame = tk.Frame(self.parent)
        buttons_frame.pack(pady=15)

        tk.Button(
            buttons_frame,
            text="Add Category",
            width=16,
            command=self.add_category
        ).pack(side="left", padx=5)

        tk.Button(
            buttons_frame,
            text="Update Category",
            width=16,
            command=self.update_category
        ).pack(side="left", padx=5)

        tk.Button(
            buttons_frame,
            text="Delete Category",
            width=16,
            command=self.delete_category
        ).pack(side="left", padx=5)

        tk.Button(
            buttons_frame,
            text="Clear",
            width=16,
            command=self.clear_form
        ).pack(side="left", padx=5)

    def load_categories(self):

        try:
            categories = get_all_categories()

            self.display_categories(categories)

        except Exception as error:
            messagebox.showerror(
                "Database Error",
                f"Could not load categories:\n{error}"
            )

    def search_categories(self):

        search_text = self.search_entry.get().strip()

        try:
            categories = get_all_categories(search_text)

            self.display_categories(categories)

        except Exception as error:
            messagebox.showerror(
                "Database Error",
                f"Could not search categories:\n{error}"
            )

    def display_categories(self, categories):

        for item in self.categories_table.get_children():
            self.categories_table.delete(item)

        for category in categories:
            self.categories_table.insert(
                "",
                "end",
                values=(
                    category[0],
                    category[1],
                    category[2] or ""
                )
            )

    def select_category(self, event):

        selected = self.categories_table.selection()

        if not selected:
            return

        values = self.categories_table.item(
            selected[0],
            "values"
        )

        self.selected_category_id = int(values[0])

        self.clear_entries()

        self.name_entry.insert(0, values[1])
        self.description_entry.insert(0, values[2])

    def validate_data(self):

        name = self.name_entry.get().strip()
        description = self.description_entry.get().strip()

        if not name:
            messagebox.showwarning(
                "Missing Data",
                "Category name is required."
            )
            return None

        try:
            if category_exists(name, self.selected_category_id):
                messagebox.showerror(
                    "Duplicate Category",
                    "This category already exists."
                )
                return None

        except Exception as error:
            messagebox.showerror(
                "Database Error",
                f"Could not validate category:\n{error}"
            )
            return None

        return name, description

    def add_category(self):

        data = self.validate_data()

        if data is None:
            return

        name, description = data

        try:
            db_add_category(name, description)

            self.load_categories()
            self.clear_form()

            messagebox.showinfo(
                "Success",
                "Category added successfully."
            )

        except Exception as error:
            messagebox.showerror(
                "Error",
                f"Could not add category:\n{error}"
            )

    def update_category(self):

        if self.selected_category_id is None:
            messagebox.showwarning(
                "No Selection",
                "Please select a category first."
            )
            return

        data = self.validate_data()

        if data is None:
            return

        name, description = data

        try:
            db_update_category(
                self.selected_category_id,
                name,
                description
            )

            self.load_categories()
            self.clear_form()

            messagebox.showinfo(
                "Success",
                "Category updated successfully."
            )

        except Exception as error:
            messagebox.showerror(
                "Error",
                f"Could not update category:\n{error}"
            )

    def delete_category(self):

        if self.selected_category_id is None:
            messagebox.showwarning(
                "No Selection",
                "Please select a category first."
            )
            return

        confirm = messagebox.askyesno(
            "Confirm Delete",
            "Are you sure you want to delete this category?"
        )

        if not confirm:
            return

        try:
            db_delete_category(self.selected_category_id)

            self.load_categories()
            self.clear_form()

            messagebox.showinfo(
                "Success",
                "Category deleted successfully."
            )

        except Exception as error:
            messagebox.showerror(
                "Cannot Delete",
                "Could not delete this category.\n"
                "It may be assigned to one or more books.\n\n"
                f"Details: {error}"
            )

    def clear_entries(self):

        self.name_entry.delete(0, tk.END)
        self.description_entry.delete(0, tk.END)

    def clear_form(self):

        self.selected_category_id = None

        self.clear_entries()

        self.categories_table.selection_remove(
            self.categories_table.selection()
        )