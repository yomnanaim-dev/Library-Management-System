import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import csv

from operations.reports_operations import (
    get_inventory_report,
    get_loan_history_report
)


class ReportsScreen:

    def __init__(self, parent):
        self.parent = parent

        self.create_widgets()
        self.generate_report()

    def create_widgets(self):

        tk.Label(
            self.parent,
            text="Library Reports",
            font=("Arial", 22, "bold")
        ).pack(pady=15)

        selection_frame = tk.Frame(self.parent)
        selection_frame.pack(fill="x", padx=20, pady=10)

        tk.Label(
            selection_frame,
            text="Select Report:"
        ).pack(side="left", padx=5)

        self.report_combo = ttk.Combobox(
            selection_frame,
            values=[
                "Inventory Report",
                "Loan History"
            ],
            state="readonly",
            width=25
        )

        self.report_combo.pack(side="left", padx=5)
        self.report_combo.set("Inventory Report")

        tk.Button(
            selection_frame,
            text="Generate Report",
            command=self.generate_report
        ).pack(side="left", padx=5)

        tk.Button(
            selection_frame,
            text="Export CSV",
            command=self.export_csv
        ).pack(side="left", padx=5)

        self.summary_frame = tk.Frame(self.parent)
        self.summary_frame.pack(fill="x", padx=20, pady=10)

        self.table_frame = tk.Frame(self.parent)
        self.table_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

        self.report_table = None
        self.current_headers = []
        self.current_rows = []

    def clear_summary(self):

        for widget in self.summary_frame.winfo_children():
            widget.destroy()

    def show_summary(self, values):

        self.clear_summary()

        for index, (label, value) in enumerate(values.items()):

            card = tk.LabelFrame(
                self.summary_frame,
                text=label,
                padx=15,
                pady=10
            )

            card.grid(
                row=0,
                column=index,
                padx=5,
                pady=5,
                sticky="nsew"
            )

            tk.Label(
                card,
                text=str(value),
                font=("Arial", 16, "bold")
            ).pack()

            self.summary_frame.grid_columnconfigure(
                index,
                weight=1
            )

    def clear_table(self):

        for widget in self.table_frame.winfo_children():
            widget.destroy()

        self.report_table = None

    def display_table(self, headers, rows):

        self.clear_table()

        self.current_headers = headers
        self.current_rows = rows

        self.report_table = ttk.Treeview(
            self.table_frame,
            columns=headers,
            show="headings",
            height=15
        )

        for header in headers:

            self.report_table.heading(
                header,
                text=header
            )

            self.report_table.column(
                header,
                width=140,
                minwidth=100,
                anchor="center"
            )

        for row in rows:
            self.report_table.insert(
                "",
                "end",
                values=row
            )

        vertical_scrollbar = ttk.Scrollbar(
            self.table_frame,
            orient="vertical",
            command=self.report_table.yview
        )

        horizontal_scrollbar = ttk.Scrollbar(
            self.table_frame,
            orient="horizontal",
            command=self.report_table.xview
        )

        self.report_table.configure(
            yscrollcommand=vertical_scrollbar.set,
            xscrollcommand=horizontal_scrollbar.set
        )

        self.report_table.pack(
            side="top",
            fill="both",
            expand=True
        )

        horizontal_scrollbar.pack(
            side="bottom",
            fill="x"
        )

        vertical_scrollbar.pack(
            side="right",
            fill="y"
        )

    def generate_report(self):

        report_type = self.report_combo.get()

        try:
            if report_type == "Inventory Report":
                self.generate_inventory_report()

            elif report_type == "Loan History":
                self.generate_loan_history_report()

        except Exception as error:
            messagebox.showerror(
                "Report Error",
                f"Could not generate report:\n{error}"
            )

    def generate_inventory_report(self):

        headers = [
            "Book ID",
            "Book Title",
            "Category",
            "Total Copies",
            "Available",
            "Borrowed",
            "Lost",
            "Damaged"
        ]

        summary, rows = get_inventory_report()

        self.show_summary(summary)
        self.display_table(headers, rows)

    def generate_loan_history_report(self):

        headers = [
            "Loan ID",
            "Member Name",
            "Book Title",
            "Copy Barcode",
            "Employee Name",
            "Loan Date",
            "Due Date",
            "Return Date",
            "Fine Amount",
            "Status"
        ]

        summary, rows = get_loan_history_report()

        self.show_summary(summary)
        self.display_table(headers, rows)

    def export_csv(self):

        if not self.current_headers:
            messagebox.showwarning(
                "No Report",
                "Please generate a report first."
            )
            return

        file_path = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[
                ("CSV Files", "*.csv")
            ],
            title="Save Report"
        )

        if not file_path:
            return

        try:
            with open(
                file_path,
                "w",
                newline="",
                encoding="utf-8-sig"
            ) as file:

                writer = csv.writer(file)
                writer.writerow(self.current_headers)
                writer.writerows(self.current_rows)

            messagebox.showinfo(
                "Success",
                "Report exported successfully."
            )

        except OSError as error:
            messagebox.showerror(
                "Export Error",
                str(error)
            )