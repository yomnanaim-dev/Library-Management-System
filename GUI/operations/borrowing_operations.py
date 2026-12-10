from datetime import datetime

from database import get_connection


def get_active_members():
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            SELECT MEMBER_ID, FULL_NAME
            FROM MEMBERS
            WHERE MEMBER_STATUS = 'ACTIVE'
            ORDER BY FULL_NAME
        """)

        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()


def get_available_books():
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            SELECT B.BOOK_ID, B.TITLE
            FROM BOOKS B
            WHERE EXISTS (
                SELECT 1
                FROM BOOK_COPIES BC
                WHERE BC.BOOK_ID = B.BOOK_ID
                AND BC.COPY_STATUS = 'AVAILABLE'
            )
            ORDER BY B.TITLE
        """)

        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()


def get_all_employees():
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            SELECT EMPLOYEE_ID, FULL_NAME
            FROM EMPLOYEES
            ORDER BY FULL_NAME
        """)

        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()


def get_all_borrowings(search_text=""):
    connection = get_connection()
    cursor = connection.cursor()

    try:
        query = """
            SELECT
                LI.LOAN_ITEM_ID,
                L.LOAN_ID,
                M.FULL_NAME,
                B.TITLE,
                E.FULL_NAME,
                L.LOAN_DATE,
                LI.DUE_DATE,
                L.LOAN_STATUS,
                LI.RETURN_DATE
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
        """

        if search_text:
            query += """
                WHERE
                    LOWER(TO_CHAR(L.LOAN_ID)) LIKE :search
                    OR LOWER(M.FULL_NAME) LIKE :search
                    OR LOWER(B.TITLE) LIKE :search
                    OR LOWER(E.FULL_NAME) LIKE :search
                    OR LOWER(L.LOAN_STATUS) LIKE :search
            """

            cursor.execute(
                query + " ORDER BY L.LOAN_ID DESC",
                {"search": f"%{search_text.lower()}%"}
            )
        else:
            cursor.execute(
                query + " ORDER BY L.LOAN_ID DESC"
            )

        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()
   


def add_borrowing(member_id, employee_id, book_id, due_date):
    connection = get_connection()
    cursor = connection.cursor()

    try:
        due_date_value = datetime.strptime(
            due_date, "%Y-%m-%d"
        )

        cursor.execute("""
            SELECT COPY_ID
            FROM BOOK_COPIES
            WHERE BOOK_ID = :book_id
            AND COPY_STATUS = 'AVAILABLE'
            AND ROWNUM = 1
            FOR UPDATE
        """, {"book_id": book_id})

        copy_record = cursor.fetchone()

        if copy_record is None:
            raise ValueError(
                "There are no available copies of this book."
            )

        copy_id = copy_record[0]

        loan_id_var = cursor.var(int)
        loan_item_id_var = cursor.var(int)

        cursor.execute("""
            BEGIN
                P_BORROW_COPY(
                    :p_member_id,
                    :p_employee_id,
                    :p_copy_id,
                    :p_due_date,
                    :p_loan_id,
                    :p_loan_item_id
                );
            END;
        """, {
            "p_member_id": member_id,
            "p_employee_id": employee_id,
            "p_copy_id": copy_id,
            "p_due_date": due_date_value,
            "p_loan_id": loan_id_var,
            "p_loan_item_id": loan_item_id_var
        })

        connection.commit()

        return (
            loan_id_var.getvalue(),
            loan_item_id_var.getvalue()
        )

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()


def cancel_borrowing(loan_id):
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            SELECT LOAN_STATUS
            FROM LOANS
            WHERE LOAN_ID = :loan_id
            FOR UPDATE
        """, {"loan_id": loan_id})

        loan = cursor.fetchone()

        if loan is None:
            raise ValueError("Borrowing not found.")

        if loan[0] != "OPEN":
            raise ValueError(
                "Only open borrowings can be cancelled."
            )

        cursor.execute("""
            SELECT COUNT(*)
            FROM LOAN_ITEMS
            WHERE LOAN_ID = :loan_id
            AND RETURN_DATE IS NOT NULL
        """, {"loan_id": loan_id})

        returned_count = cursor.fetchone()[0]

        if returned_count > 0:
            raise ValueError(
                "This borrowing has returned items."
            )

        cursor.execute("""
            UPDATE LOANS
            SET LOAN_STATUS = 'CANCELLED'
            WHERE LOAN_ID = :loan_id
        """, {"loan_id": loan_id})

        cursor.execute("""
            UPDATE BOOK_COPIES
            SET COPY_STATUS = 'AVAILABLE'
            WHERE COPY_ID IN (
                SELECT COPY_ID
                FROM LOAN_ITEMS
                WHERE LOAN_ID = :loan_id
                AND RETURN_DATE IS NULL
            )
        """, {"loan_id": loan_id})

        connection.commit()

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()


def return_borrowing(loan_item_id):
    connection = get_connection()
    cursor = connection.cursor()

    try:
        fine_var = cursor.var(int)

        cursor.execute("""
            BEGIN
                P_RETURN_COPY(
                    :p_loan_item_id,
                    :p_return_date,
                    :p_fine
                );
            END;
        """, {
            "p_loan_item_id": loan_item_id,
            "p_return_date": datetime.now(),
            "p_fine": fine_var
        })

        fine = fine_var.getvalue()

        connection.commit()

        return fine

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()