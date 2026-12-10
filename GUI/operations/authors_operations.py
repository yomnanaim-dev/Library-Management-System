from database import get_connection


def get_all_authors(search_text=""):

    connection = get_connection()
    cursor = connection.cursor()

    try:
        search_value = (
            f"%{search_text.strip()}%"
            if search_text.strip()
            else None
        )

        cursor.execute("""
            SELECT AUTHOR_ID, AUTHOR_NAME, COUNTRY
            FROM AUTHORS
            WHERE
                :search_value IS NULL
                OR LOWER(AUTHOR_NAME) LIKE LOWER(:search_value)
                OR LOWER(COUNTRY) LIKE LOWER(:search_value)
            ORDER BY AUTHOR_ID
        """, search_value=search_value)

        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()


def author_exists(name, exclude_id=None):

    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            SELECT COUNT(*)
            FROM AUTHORS
            WHERE LOWER(AUTHOR_NAME) = LOWER(:name)
              AND (:exclude_id IS NULL OR AUTHOR_ID != :exclude_id)
        """, {
            "name": name,
            "exclude_id": exclude_id
        })

        return cursor.fetchone()[0] > 0

    finally:
        cursor.close()
        connection.close()


def add_author(name, country):

    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            INSERT INTO AUTHORS (
                AUTHOR_ID, AUTHOR_NAME, COUNTRY
            )
            VALUES (
                SEQ_AUTHORS.NEXTVAL, :name, :country
            )
        """, {
            "name": name,
            "country": country
        })

        connection.commit()

    except:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()


def update_author(author_id, name, country):

    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            UPDATE AUTHORS
            SET AUTHOR_NAME = :name,
                COUNTRY = :country
            WHERE AUTHOR_ID = :author_id
        """, {
            "name": name,
            "country": country,
            "author_id": author_id
        })

        connection.commit()

    except:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()


def delete_author(author_id):

    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            DELETE FROM AUTHORS
            WHERE AUTHOR_ID = :author_id
        """, author_id=author_id)

        connection.commit()

    except:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()