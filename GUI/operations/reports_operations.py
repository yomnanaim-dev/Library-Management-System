from database import get_connection


def get_inventory_report():
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            SELECT
                B.BOOK_ID,
                B.TITLE,
                C.CATEGORY_NAME,
                COUNT(BC.COPY_ID),
                NVL(SUM(
                    CASE WHEN BC.COPY_STATUS = 'AVAILABLE'
                    THEN 1 ELSE 0 END
                ), 0),
                NVL(SUM(
                    CASE WHEN BC.COPY_STATUS = 'BORROWED'
                    THEN 1 ELSE 0 END
                ), 0),
                NVL(SUM(
                    CASE WHEN BC.COPY_STATUS = 'LOST'
                    THEN 1 ELSE 0 END
                ), 0),
                NVL(SUM(
                    CASE WHEN BC.COPY_STATUS = 'DAMAGED'
                    THEN 1 ELSE 0 END
                ), 0)
            FROM BOOKS B
            LEFT JOIN CATEGORIES C
                ON B.CATEGORY_ID = C.CATEGORY_ID
            LEFT JOIN BOOK_COPIES BC
                ON B.BOOK_ID = BC.BOOK_ID
            GROUP BY
                B.BOOK_ID,
                B.TITLE,
                C.CATEGORY_NAME
            ORDER BY B.BOOK_ID
        """)

        rows = cursor.fetchall()

        cursor.execute("""
            SELECT
                COUNT(DISTINCT B.BOOK_ID),
                COUNT(BC.COPY_ID),
                NVL(SUM(
                    CASE WHEN BC.COPY_STATUS = 'AVAILABLE'
                    THEN 1 ELSE 0 END
                ), 0),
                NVL(SUM(
                    CASE WHEN BC.COPY_STATUS = 'BORROWED'
                    THEN 1 ELSE 0 END
                ), 0),
                NVL(SUM(
                    CASE WHEN BC.COPY_STATUS = 'LOST'
                    THEN 1 ELSE 0 END
                ), 0),
                NVL(SUM(
                    CASE WHEN BC.COPY_STATUS = 'DAMAGED'
                    THEN 1 ELSE 0 END
                ), 0)
            FROM BOOKS B
            LEFT JOIN BOOK_COPIES BC
                ON B.BOOK_ID = BC.BOOK_ID
        """)

        summary_row = cursor.fetchone()

        summary = {
            "Total Books": summary_row[0],
            "Total Copies": summary_row[1],
            "Available": summary_row[2],
            "Borrowed": summary_row[3],
            "Lost": summary_row[4],
            "Damaged": summary_row[5]
        }

        return summary, rows

    finally:
        cursor.close()
        connection.close()


def get_loan_history_report():
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            SELECT
                L.LOAN_ID,
                M.FULL_NAME,
                B.TITLE,
                BC.BARCODE,
                E.FULL_NAME,
                L.LOAN_DATE,
                LI.DUE_DATE,
                LI.RETURN_DATE,
                NVL(LI.FINE_AMOUNT, 0),
                L.LOAN_STATUS
            FROM LOANS L
            JOIN MEMBERS M
                ON L.MEMBER_ID = M.MEMBER_ID
            JOIN EMPLOYEES E
                ON L.EMPLOYEE_ID = E.EMPLOYEE_ID
            JOIN LOAN_ITEMS LI
                ON L.LOAN_ID = LI.LOAN_ID
            JOIN BOOK_COPIES BC
                ON LI.COPY_ID = BC.COPY_ID
            JOIN BOOKS B
                ON BC.BOOK_ID = B.BOOK_ID
            ORDER BY L.LOAN_ID DESC
        """)

        database_rows = cursor.fetchall()

        rows = []
        active_loans = set()
        cancelled_loans = set()
        returned_items = 0
        total_fines = 0

        for row in database_rows:
            (
                loan_id,
                member,
                book,
                barcode,
                employee,
                loan_date,
                due_date,
                return_date,
                fine,
                loan_status
            ) = row

            fine = fine or 0

            if return_date is not None:
                status = "Returned"
                returned_items += 1

            elif loan_status == "CANCELLED":
                status = "Cancelled"

            else:
                status = "Borrowed"

            if loan_status == "OPEN":
                active_loans.add(loan_id)

            elif loan_status == "CANCELLED":
                cancelled_loans.add(loan_id)

            total_fines += fine

            rows.append((
                loan_id,
                member,
                book,
                barcode,
                employee,
                loan_date,
                due_date,
                return_date or "",
                fine,
                status
            ))

        summary = {
            "Active Loans": len(active_loans),
            "Returned Items": returned_items,
            "Cancelled Loans": len(cancelled_loans),
            "Total Fines": total_fines
        }

        return summary, rows

    finally:
        cursor.close()
        connection.close()