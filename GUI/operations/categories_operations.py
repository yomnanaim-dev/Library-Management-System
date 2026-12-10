from database import get_connection


def get_all_categories(search_text=""):

    connection = get_connection()
    cursor = connection.cursor()

    try:
        search_value = (
            f"%{search_text.strip()}%"
            if search_text.strip()
            else None
        )

        cursor.execute("""
            SELECT CATEGORY_ID, CATEGORY_NAME, DESCRIPTION
            FROM CATEGORIES
            WHERE
                :search_value IS NULL
                OR LOWER(CATEGORY_NAME) LIKE LOWER(:search_value)
                OR LOWER(DESCRIPTION) LIKE LOWER(:search_value)
            ORDER BY CATEGORY_ID
        """, search_value=search_value)

        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()


def category_exists(name, exclude_id=None):

    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            SELECT COUNT(*)
            FROM CATEGORIES
            WHERE LOWER(CATEGORY_NAME) = LOWER(:name)
              AND (:exclude_id IS NULL OR CATEGORY_ID != :exclude_id)
        """, {
            "name": name,
            "exclude_id": exclude_id
        })

        return cursor.fetchone()[0] > 0

    finally:
        cursor.close()
        connection.close()


def add_category(name, description):

    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            INSERT INTO CATEGORIES (
                CATEGORY_ID, CATEGORY_NAME, DESCRIPTION
            )
            VALUES (
                SEQ_CATEGORIES.NEXTVAL, :name, :description
            )
        """, {
            "name": name,
            "description": description
        })

        connection.commit()

    except:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()


def update_category(category_id, name, description):

    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            UPDATE CATEGORIES
            SET CATEGORY_NAME = :name,
                DESCRIPTION = :description
            WHERE CATEGORY_ID = :category_id
        """, {
            "name": name,
            "description": description,
            "category_id": category_id
        })

        connection.commit()

    except:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()


def delete_category(category_id):

    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            DELETE FROM CATEGORIES
            WHERE CATEGORY_ID = :category_id
        """, category_id=category_id)

        connection.commit()

    except:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()