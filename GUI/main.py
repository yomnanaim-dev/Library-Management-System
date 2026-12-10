import tkinter as tk

from screens.books import BooksScreen
from screens.members import MembersScreen
from screens.authors import AuthorsScreen
from screens.borrowing import BorrowingScreen
from screens.returns import ReturnsScreen
from screens.reports import ReportsScreen
from screens.categories import CategoriesScreen
from screens.employees import EmployeesScreen

from data_store import DataStore


class LibraryApp:

    def __init__(self, root):
        self.root = root
        self.root.title("Library Management System")
        self.root.geometry("1200x750")
        self.root.minsize(950, 600)

        self.current_screen = None
        self.current_screen_name = None

        self.create_main_layout()
        self.show_dashboard()

    def create_main_layout(self):

        self.sidebar = tk.Frame(
            self.root,
            bg="#243447",
            width=220
        )
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        tk.Label(
            self.sidebar,
            text="LIBRARY SYSTEM",
            bg="#243447",
            fg="white",
            font=("Arial", 16, "bold")
        ).pack(pady=30)

        navigation_items = [
            ("Dashboard", self.show_dashboard),
            ("Books", lambda: self.navigate("Books")),
            ("Categories", lambda: self.navigate("Categories")),
            ("Authors", lambda: self.navigate("Authors")),
            ("Members", lambda: self.navigate("Members")),
            ("Employees", lambda: self.navigate("Employees")),
            ("Borrowing", lambda: self.navigate("Borrowing")),
            ("Returns", lambda: self.navigate("Returns")),
            ("Reports", lambda: self.navigate("Reports"))
        ]

        for text, command in navigation_items:
            tk.Button(
                self.sidebar,
                text=text,
                command=command,
                bg="#34495e",
                fg="white",
                activebackground="#456789",
                activeforeground="white",
                relief="flat",
                font=("Arial", 12),
                anchor="w",
                padx=20,
                height=2
            ).pack(fill="x", padx=12, pady=5)

        self.content = tk.Frame(
            self.root,
            bg="#f4f6f8"
        )
        self.content.pack(
            side="right",
            fill="both",
            expand=True
        )

    def clear_content(self):
        for widget in self.content.winfo_children():
            widget.destroy()

    def navigate(self, screen_name):

        self.clear_content()
        self.current_screen_name = screen_name

        if screen_name == "Books":
            self.current_screen = BooksScreen(self.content)

        elif screen_name == "Categories":
            self.current_screen = CategoriesScreen(self.content)

        elif screen_name == "Authors":
            self.current_screen = AuthorsScreen(self.content)

        elif screen_name == "Members":
            self.current_screen = MembersScreen(self.content)

        elif screen_name == "Employees":
            self.current_screen = EmployeesScreen(self.content)

        elif screen_name == "Borrowing":
            self.current_screen = BorrowingScreen(self.content)

        elif screen_name == "Returns":
            self.current_screen = ReturnsScreen(self.content)

        elif screen_name == "Reports":
            self.current_screen = ReportsScreen(self.content)

    def get_dashboard_statistics(self):

        total_books = len(DataStore.books)
        total_copies = len(DataStore.book_copies)

        available_copies = sum(
            1 for copy in DataStore.book_copies
            if copy["copy_status"] == "AVAILABLE"
        )

        total_members = len(DataStore.members)
        total_authors = len(DataStore.authors)
        total_employees = len(DataStore.employees)

        active_loans = sum(
            1 for loan in DataStore.loans
            if loan["loan_status"] == "OPEN"
        )

        return (
            total_books,
            total_copies,
            available_copies,
            total_members,
            total_authors,
            total_employees,
            active_loans
        )

    def show_dashboard(self):

        self.clear_content()
        self.current_screen_name = "Dashboard"
        self.current_screen = None

        tk.Label(
            self.content,
            text="Dashboard",
            bg="#f4f6f8",
            font=("Arial", 26, "bold")
        ).pack(pady=30)

        statistics = [
            ("Book Titles", len(DataStore.books)),
            ("Total Copies", len(DataStore.book_copies)),
            (
                "Available Copies",
                sum(
                    1 for copy in DataStore.book_copies
                    if copy["copy_status"] == "AVAILABLE"
                )
            ),
            ("Members", len(DataStore.members)),
            ("Authors", len(DataStore.authors)),
            ("Employees", len(DataStore.employees)),
            (
                "Active Loans",
                sum(
                    1 for loan in DataStore.loans
                    if loan["loan_status"] == "OPEN"
                )
            )
        ]

        cards_frame = tk.Frame(
            self.content,
            bg="#f4f6f8"
        )
        cards_frame.pack(fill="x", padx=25, pady=20)

        for index, (title, value) in enumerate(statistics):

            card = tk.LabelFrame(
                cards_frame,
                text=title,
                bg="white",
                font=("Arial", 11, "bold"),
                padx=15,
                pady=15
            )

            card.grid(
                row=index // 3,
                column=index % 3,
                padx=8,
                pady=10,
                sticky="nsew"
            )

            tk.Label(
                card,
                text=str(value),
                bg="white",
                font=("Arial", 22, "bold")
            ).pack()

        for column in range(3):
            cards_frame.grid_columnconfigure(column, weight=1)

        tk.Button(
            self.content,
            text="Refresh Dashboard",
            command=self.show_dashboard,
            font=("Arial", 11),
            padx=15,
            pady=8
        ).pack(pady=20)

        tk.Label(
            self.content,
            text="Welcome to Library Management System",
            bg="#f4f6f8",
            font=("Arial", 15)
        ).pack(pady=15)


if __name__ == "__main__":

    print("Application is starting...")

    root = tk.Tk()
    app = LibraryApp(root)
    root.mainloop()