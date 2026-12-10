from database import get_connection


def get_all_members(search_text=""):
    connection = get_connection()
    cursor = connection.cursor()

    try:
        search_value = (
            f"%{search_text.strip()}%"
            if search_text.strip()
            else None
        )

        cursor.execute("""
            SELECT
                MEMBER_ID,
                FULL_NAME,
                EMAIL,
                PHONE,
                ADDRESS,
                JOIN_DATE,
                MEMBER_STATUS
            FROM MEMBERS
            WHERE
                :search_value IS NULL
                OR LOWER(FULL_NAME) LIKE LOWER(:search_value)
                OR LOWER(EMAIL) LIKE LOWER(:search_value)
                OR PHONE LIKE :search_value
                OR LOWER(ADDRESS) LIKE LOWER(:search_value)
                OR LOWER(MEMBER_STATUS) LIKE LOWER(:search_value)
            ORDER BY MEMBER_ID
        """, search_value=search_value)

        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()


def member_email_exists(email, exclude_id=None):
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            SELECT COUNT(*)
            FROM MEMBERS
            WHERE LOWER(EMAIL) = LOWER(:email)
              AND (:exclude_id IS NULL OR MEMBER_ID != :exclude_id)
        """, {
            "email": email,
            "exclude_id": exclude_id
        })

        return cursor.fetchone()[0] > 0

    finally:
        cursor.close()
        connection.close()


def add_member(name, email, phone, address, join_date, status):
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            INSERT INTO MEMBERS (
                MEMBER_ID,
                FULL_NAME,
                EMAIL,
                PHONE,
                ADDRESS,
                JOIN_DATE,
                MEMBER_STATUS
            )
            VALUES (
                SEQ_MEMBERS.NEXTVAL,
                :name,
                :email,
                :phone,
                :address,
                TO_DATE(:join_date, 'YYYY-MM-DD'),
                :status
            )
        """, {
            "name": name,
            "email": email,
            "phone": phone,
            "address": address,
            "join_date": join_date,
            "status": status
        })

        connection.commit()

    except:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()


def update_member(member_id, name, email, phone, address, join_date, status):
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            UPDATE MEMBERS
            SET
                FULL_NAME = :name,
                EMAIL = :email,
                PHONE = :phone,
                ADDRESS = :address,
                JOIN_DATE = TO_DATE(:join_date, 'YYYY-MM-DD'),
                MEMBER_STATUS = :status
            WHERE MEMBER_ID = :member_id
        """, {
            "name": name,
            "email": email,
            "phone": phone,
            "address": address,
            "join_date": join_date,
            "status": status,
            "member_id": member_id
        })

        connection.commit()

    except:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()


def delete_member(member_id):
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            DELETE FROM MEMBERS
            WHERE MEMBER_ID = :member_id
        """, member_id=member_id)

        connection.commit()

    except:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()