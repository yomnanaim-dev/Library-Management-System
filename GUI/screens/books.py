import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date

from operations.books_operations import (
    get_all_books,
    get_all_authors,
    get_all_categories,
    get_book_details,
    add_book,
    update_book,
    delete_book
)


class BooksScreen:

    def __init__(self, parent):
        self.parent = parent
        self.selected_book_id = None

        self.create_widgets()
        self.load_books()

    def create_widgets(self):

        tk.Label(
            self.parent,
            text="Books Management",
            font=("Arial", 22, "bold"),
            bg="#f4f6f8"
        ).pack(pady=15)

        search_frame = tk.Frame(self.parent, bg="#f4f6f8")
        search_frame.pack(fill="x", padx=20, pady=10)

        tk.Label(
            search_frame,
            text="Search:",
            bg="#f4f6f8"
        ).pack(side="left", padx=5)

        self.search_entry = tk.Entry(search_frame, width=30)
        self.search_entry.pack(side="left", padx=5)

        tk.Button(
            search_frame,
            text="Search",
            command=self.search_books
        ).pack(side="left", padx=5)

        tk.Button(
            search_frame,
            text="Show All",
            command=self.load_books
        ).pack(side="left", padx=5)

        columns = (
            "Book ID",
            "ISBN",
            "Title",
            "Author",
            "Category",
            "Total Copies",
            "Available"
        )

        self.books_table = ttk.Treeview(
            self.parent,
            columns=columns,
            show="headings",
            height=10
        )

        for column in columns:
            self.books_table.heading(column, text=column)
            self.books_table.column(
                column,
                width=125,
                anchor="center"
            )

        self.books_table.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

        self.books_table.bind(
            "<<TreeviewSelect>>",
            self.select_book
        )

        form_frame = tk.LabelFrame(
            self.parent,
            text="Book Information",
            padx=15,
            pady=15
        )
        form_frame.pack(fill="x", padx=20, pady=10)

        tk.Label(form_frame, text="ISBN:").grid(
            row=0, column=0, padx=5, pady=7, sticky="w"
        )

        self.isbn_entry = tk.Entry(form_frame, width=25)
        self.isbn_entry.grid(row=0, column=1, padx=5, pady=7)

        tk.Label(form_frame, text="Book Title:").grid(
            row=0, column=2, padx=5, pady=7, sticky="w"
        )

        self.title_entry = tk.Entry(form_frame, width=25)
        self.title_entry.grid(row=0, column=3, padx=5, pady=7)

        tk.Label(form_frame, text="Author:").grid(
            row=1, column=0, padx=5, pady=7, sticky="w"
        )

        self.author_combo = ttk.Combobox(
            form_frame,
            width=23,
            state="readonly"
        )
        self.author_combo.grid(row=1, column=1, padx=5, pady=7)

        tk.Label(form_frame, text="Category:").grid(
            row=1, column=2, padx=5, pady=7, sticky="w"
        )

        self.category_combo = ttk.Combobox(
            form_frame,
            width=23,
            state="readonly"
        )
        self.category_combo.grid(row=1, column=3, padx=5, pady=7)

        tk.Label(form_frame, text="Publisher:").grid(
            row=2, column=0, padx=5, pady=7, sticky="w"
        )

        self.publisher_entry = tk.Entry(form_frame, width=25)
        self.publisher_entry.grid(row=2, column=1, padx=5, pady=7)

        tk.Label(form_frame, text="Publish Year:").grid(
            row=2, column=2, padx=5, pady=7, sticky="w"
        )

        self.year_entry = tk.Entry(form_frame, width=25)
        self.year_entry.grid(row=2, column=3, padx=5, pady=7)

        tk.Label(form_frame, text="Price:").grid(
            row=3, column=0, padx=5, pady=7, sticky="w"
        )

        self.price_entry = tk.Entry(form_frame, width=25)
        self.price_entry.grid(row=3, column=1, padx=5, pady=7)

        tk.Label(form_frame, text="Copies to Add:").grid(
            row=3, column=2, padx=5, pady=7, sticky="w"
        )

        self.copies_entry = tk.Entry(form_frame, width=25)
        self.copies_entry.grid(row=3, column=3, padx=5, pady=7)
        self.copies_entry.insert(0, "1")

        self.load_dropdowns()

        buttons_frame = tk.Frame(self.parent, bg="#f4f6f8")
        buttons_frame.pack(pady=12)

        tk.Button(
            buttons_frame,
            text="Add Book",
            width=15,
            command=self.add_book
        ).pack(side="left", padx=5)

        tk.Button(
            buttons_frame,
            text="Update Book",
            width=15,
            command=self.update_book
        ).pack(side="left", padx=5)

        tk.Button(
            buttons_frame,
            text="Delete Book",
            width=15,
            command=self.delete_book
        ).pack(side="left", padx=5)

        tk.Button(
            buttons_frame,
            text="Clear",
            width=15,
            command=self.clear_form
        ).pack(side="left", padx=5)

    def load_dropdowns(self):

        authors = get_all_authors()
        categories = get_all_categories()

        self.author_map = {
            author_name: author_id
            for author_id, author_name in authors
        }

        self.category_map = {
            category_name: category_id
            for category_id, category_name in categories
        }

        self.author_combo["values"] = list(self.author_map.keys())
        self.category_combo["values"] = list(self.category_map.keys())

    def load_books(self):

        for item in self.books_table.get_children():
            self.books_table.delete(item)

        try:
            books = get_all_books()

            for book in books:
                self.books_table.insert(
                    "",
                    "end",
                    values=book
                )

        except Exception as error:
            messagebox.showerror(
                "Database Error",
                f"Could not load books:\n{error}"
            )

    def search_books(self):

        search_text = self.search_entry.get().strip()

        for item in self.books_table.get_children():
            self.books_table.delete(item)

        try:
            books = get_all_books(search_text)

            for book in books:
                self.books_table.insert(
                    "",
                    "end",
                    values=book
                )

        except Exception as error:
            messagebox.showerror(
                "Database Error",
                f"Search failed:\n{error}"
            )

    def select_book(self, event):

        selected = self.books_table.selection()

        if not selected:
            return

        values = self.books_table.item(
            selected[0],
            "values"
        )

        self.selected_book_id = int(values[0])

        try:
            book = get_book_details(self.selected_book_id)

            if book is None:
                messagebox.showerror(
                    "Error",
                    "Book details were not found."
                )
                return

            (
                book_id,
                isbn,
                title,
                category_id,
                publisher,
                year,
                price,
                author_id
            ) = book

            self.clear_entries()

            self.isbn_entry.insert(0, isbn or "")
            self.title_entry.insert(0, title or "")
            self.publisher_entry.insert(0, publisher or "")
            self.year_entry.insert(0, str(year or ""))
            self.price_entry.insert(0, str(price or ""))

            for category_name, current_id in self.category_map.items():
                if current_id == category_id:
                    self.category_combo.set(category_name)
                    break

            for author_name, current_id in self.author_map.items():
                if current_id == author_id:
                    self.author_combo.set(author_name)
                    break

            self.copies_entry.insert(0, "0")

        except Exception as error:
            messagebox.showerror(
                "Database Error",
                f"Could not load book details:\n{error}"
            )

    def validate_data(self):

        isbn = self.isbn_entry.get().strip()
        title = self.title_entry.get().strip()
        author_name = self.author_combo.get().strip()
        category_name = self.category_combo.get().strip()
        publisher = self.publisher_entry.get().strip()
        year = self.year_entry.get().strip()
        price = self.price_entry.get().strip()
        copies = self.copies_entry.get().strip()

        if not all([
            isbn, title, author_name, category_name,
            publisher, year, price, copies
        ]):
            messagebox.showwarning(
                "Missing Data",
                "Please fill in all book fields."
            )
            return None

        try:
            year = int(year)

            if year < 1000 or year > date.today().year:
                raise ValueError

        except ValueError:
            messagebox.showerror(
                "Invalid Year",
                "Please enter a valid publication year."
            )
            return None

        try:
            price = float(price)

            if price < 0:
                raise ValueError

        except ValueError:
            messagebox.showerror(
                "Invalid Price",
                "Price must be a non-negative number."
            )
            return None

        try:
            copies = int(copies)

            if copies < 0:
                raise ValueError

        except ValueError:
            messagebox.showerror(
                "Invalid Copies",
                "Copies to Add must be a non-negative integer."
            )
            return None

        return (
            isbn,
            title,
            self.author_map[author_name],
            self.category_map[category_name],
            publisher,
            year,
            price,
            copies
        )

    def add_book(self):

        if self.selected_book_id is not None:
            messagebox.showwarning(
                "Selected Book",
                "Click Clear before adding a new book."
            )
            return

        data = self.validate_data()

        if data is None:
            return

        (
            isbn, title, author_id, category_id,
            publisher, year, price, copies
        ) = data

        if copies < 1:
            messagebox.showwarning(
                "Invalid Copies",
                "A new book must have at least one copy."
            )
            return

        try:
            add_book(
                isbn, title, author_id, category_id,
                publisher, year, price, copies
            )

            self.load_books()
            self.clear_form()

            messagebox.showinfo(
                "Success",
                "Book and copies added successfully."
            )

        except Exception as error:
            messagebox.showerror(
                "Database Error",
                f"Could not add book:\n{error}"
            )

    def update_book(self):

        if self.selected_book_id is None:
            messagebox.showwarning(
                "No Selection",
                "Please select a book first."
            )
            return

        data = self.validate_data()

        if data is None:
            return

        (
            isbn, title, author_id, category_id,
            publisher, year, price, copies
        ) = data

        try:
            update_book(
                self.selected_book_id,
                isbn, title, author_id, category_id,
                publisher, year, price, copies
            )

            self.load_books()
            self.clear_form()

            messagebox.showinfo(
                "Success",
                "Book updated successfully."
            )

        except Exception as error:
            messagebox.showerror(
                "Database Error",
                f"Could not update book:\n{error}"
            )

    def delete_book(self):

        if self.selected_book_id is None:
            messagebox.showwarning(
                "No Selection",
                "Please select a book first."
            )
            return

        confirm = messagebox.askyesno(
            "Confirm Delete",
            "Are you sure you want to delete this book and its copies?"
        )

        if not confirm:
            return

        try:
            delete_book(self.selected_book_id)

            self.load_books()
            self.clear_form()

            messagebox.showinfo(
                "Success",
                "Book deleted successfully."
            )

        except ValueError as error:
            messagebox.showerror(
                "Cannot Delete",
                str(error)
            )

        except Exception as error:
            messagebox.showerror(
                "Database Error",
                f"Could not delete book:\n{error}"
            )

    def clear_entries(self):

        self.isbn_entry.delete(0, tk.END)
        self.title_entry.delete(0, tk.END)
        self.publisher_entry.delete(0, tk.END)
        self.year_entry.delete(0, tk.END)
        self.price_entry.delete(0, tk.END)
        self.copies_entry.delete(0, tk.END)

        self.author_combo.set("")
        self.category_combo.set("")

    def clear_form(self):

        self.selected_book_id = None

        self.clear_entries()

        self.copies_entry.insert(0, "1")

        self.books_table.selection_remove(
            self.books_table.selection()
        )