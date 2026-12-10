from database import get_connection


def get_all_books(search_text=""):

    connection = get_connection()
    cursor = connection.cursor()

    try:
        search_value = f"%{search_text.strip()}%" if search_text.strip() else None

        cursor.execute("""
            SELECT
                b.BOOK_ID,
                b.ISBN,
                b.TITLE,
                (
                    SELECT LISTAGG(a.AUTHOR_NAME, ', ')
                           WITHIN GROUP (ORDER BY a.AUTHOR_NAME)
                    FROM BOOK_AUTHORS ba
                    JOIN AUTHORS a ON ba.AUTHOR_ID = a.AUTHOR_ID
                    WHERE ba.BOOK_ID = b.BOOK_ID
                ) AS AUTHORS,
                c.CATEGORY_NAME,
                (
                    SELECT COUNT(*)
                    FROM BOOK_COPIES bc
                    WHERE bc.BOOK_ID = b.BOOK_ID
                ) AS TOTAL_COPIES,
                (
                    SELECT COUNT(*)
                    FROM BOOK_COPIES bc
                    WHERE bc.BOOK_ID = b.BOOK_ID
                      AND bc.COPY_STATUS = 'AVAILABLE'
                ) AS AVAILABLE_COPIES
            FROM BOOKS b
            JOIN CATEGORIES c ON b.CATEGORY_ID = c.CATEGORY_ID
            WHERE
                :search_value IS NULL
                OR LOWER(b.ISBN) LIKE LOWER(:search_value)
                OR LOWER(b.TITLE) LIKE LOWER(:search_value)
                OR LOWER(c.CATEGORY_NAME) LIKE LOWER(:search_value)
                OR EXISTS (
                    SELECT 1
                    FROM BOOK_AUTHORS ba
                    JOIN AUTHORS a ON ba.AUTHOR_ID = a.AUTHOR_ID
                    WHERE ba.BOOK_ID = b.BOOK_ID
                      AND LOWER(a.AUTHOR_NAME) LIKE LOWER(:search_value)
                )
            ORDER BY b.BOOK_ID
        """, search_value=search_value)

        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()


def get_all_authors():

    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            SELECT AUTHOR_ID, AUTHOR_NAME
            FROM AUTHORS
            ORDER BY AUTHOR_NAME
        """)
        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()


def get_all_categories():

    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            SELECT CATEGORY_ID, CATEGORY_NAME
            FROM CATEGORIES
            ORDER BY CATEGORY_NAME
        """)
        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()


def get_book_details(book_id):

    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            SELECT
                b.BOOK_ID,
                b.ISBN,
                b.TITLE,
                b.CATEGORY_ID,
                b.PUBLISHER,
                b.PUBLISH_YEAR,
                b.PRICE,
                (
                    SELECT MIN(ba.AUTHOR_ID)
                    FROM BOOK_AUTHORS ba
                    WHERE ba.BOOK_ID = b.BOOK_ID
                )
            FROM BOOKS b
            WHERE b.BOOK_ID = :book_id
        """, book_id=book_id)

        return cursor.fetchone()

    finally:
        cursor.close()
        connection.close()


def add_book(isbn, title, author_id, category_id,
             publisher, year, price, copies):

    connection = get_connection()
    cursor = connection.cursor()

    try:
        book_id_var = cursor.var(int)

        cursor.execute("""
            INSERT INTO BOOKS (
                BOOK_ID, ISBN, TITLE, CATEGORY_ID,
                PUBLISHER, PUBLISH_YEAR, PRICE
            )
            VALUES (
                SEQ_BOOKS.NEXTVAL, :isbn, :title, :category_id,
                :publisher, :year, :price
            )
            RETURNING BOOK_ID INTO :book_id
        """, {
            "isbn": isbn,
            "title": title,
            "category_id": category_id,
            "publisher": publisher,
            "year": year,
            "price": price,
            "book_id": book_id_var
        })

        book_id_result = book_id_var.getvalue()
        book_id = book_id_result[0] if isinstance(
            book_id_result, list
        ) else book_id_result

        cursor.execute("""
            INSERT INTO BOOK_AUTHORS (BOOK_ID, AUTHOR_ID)
            VALUES (:book_id, :author_id)
        """, {
            "book_id": book_id,
            "author_id": author_id
        })

        for index in range(copies):
            cursor.execute("""
                INSERT INTO BOOK_COPIES (
                    COPY_ID, BOOK_ID, BARCODE,
                    COPY_STATUS, ACQUISITION_DATE
                )
                VALUES (
                    SEQ_BOOK_COPIES.NEXTVAL, :book_id,
                    :barcode, 'AVAILABLE', SYSDATE
                )
            """, {
                "book_id": book_id,
                "barcode": f"LIB-{book_id}-{index + 1}"
            })

        connection.commit()
        return book_id

    except:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()


def update_book(book_id, isbn, title, author_id, category_id,
                publisher, year, price, copies):

    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            UPDATE BOOKS
            SET ISBN = :isbn,
                TITLE = :title,
                CATEGORY_ID = :category_id,
                PUBLISHER = :publisher,
                PUBLISH_YEAR = :year,
                PRICE = :price
            WHERE BOOK_ID = :book_id
        """, {
            "isbn": isbn,
            "title": title,
            "category_id": category_id,
            "publisher": publisher,
            "year": year,
            "price": price,
            "book_id": book_id
        })

        cursor.execute("""
            DELETE FROM BOOK_AUTHORS
            WHERE BOOK_ID = :book_id
        """, book_id=book_id)

        cursor.execute("""
            INSERT INTO BOOK_AUTHORS (BOOK_ID, AUTHOR_ID)
            VALUES (:book_id, :author_id)
        """, {
            "book_id": book_id,
            "author_id": author_id
        })

        for index in range(copies):
            cursor.execute("""
                INSERT INTO BOOK_COPIES (
                    COPY_ID, BOOK_ID, BARCODE,
                    COPY_STATUS, ACQUISITION_DATE
                )
                VALUES (
                    SEQ_BOOK_COPIES.NEXTVAL, :book_id,
                    :barcode, 'AVAILABLE', SYSDATE
                )
            """, {
                "book_id": book_id,
                "barcode": f"LIB-{book_id}-{index + 1}-{index + 100}"
            })

        connection.commit()

    except:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()


def delete_book(book_id):

    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            SELECT COUNT(*)
            FROM LOAN_ITEMS li
            JOIN BOOK_COPIES bc ON li.COPY_ID = bc.COPY_ID
            WHERE bc.BOOK_ID = :book_id
        """, book_id=book_id)

        if cursor.fetchone()[0] > 0:
            raise ValueError(
                "This book has loan history and cannot be deleted."
            )

        cursor.execute("""
            DELETE FROM BOOK_AUTHORS
            WHERE BOOK_ID = :book_id
        """, book_id=book_id)

        cursor.execute("""
            DELETE FROM BOOK_COPIES
            WHERE BOOK_ID = :book_id
        """, book_id=book_id)

        cursor.execute("""
            DELETE FROM BOOKS
            WHERE BOOK_ID = :book_id
        """, book_id=book_id)

        connection.commit()

    except:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()