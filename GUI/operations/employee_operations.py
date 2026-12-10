from database import get_connection


def get_all_employees(search_text=""):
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
                EMPLOYEE_ID,
                FULL_NAME,
                PHONE,
                EMAIL,
                JOB_TITLE,
                HIRE_DATE
            FROM EMPLOYEES
            WHERE
                :search_value IS NULL
                OR TO_CHAR(EMPLOYEE_ID) LIKE :search_value
                OR LOWER(FULL_NAME) LIKE LOWER(:search_value)
                OR PHONE LIKE :search_value
                OR LOWER(EMAIL) LIKE LOWER(:search_value)
                OR LOWER(JOB_TITLE) LIKE LOWER(:search_value)
            ORDER BY EMPLOYEE_ID
        """, search_value=search_value)

        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()


def employee_email_exists(email, exclude_id=None):
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            SELECT COUNT(*)
            FROM EMPLOYEES
            WHERE LOWER(EMAIL) = LOWER(:email)
              AND (:exclude_id IS NULL OR EMPLOYEE_ID != :exclude_id)
        """, {
            "email": email,
            "exclude_id": exclude_id
        })

        return cursor.fetchone()[0] > 0

    finally:
        cursor.close()
        connection.close()


def add_employee(name, phone, email, job_title, hire_date):
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            INSERT INTO EMPLOYEES (
                EMPLOYEE_ID,
                FULL_NAME,
                PHONE,
                EMAIL,
                JOB_TITLE,
                HIRE_DATE
            )
            VALUES (
                SEQ_EMPLOYEES.NEXTVAL,
                :name,
                :phone,
                :email,
                :job_title,
                TO_DATE(:hire_date, 'YYYY-MM-DD')
            )
        """, {
            "name": name,
            "phone": phone,
            "email": email,
            "job_title": job_title,
            "hire_date": hire_date
        })

        connection.commit()

    except:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()


def update_employee(employee_id, name, phone, email, job_title, hire_date):
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            UPDATE EMPLOYEES
            SET
                FULL_NAME = :name,
                PHONE = :phone,
                EMAIL = :email,
                JOB_TITLE = :job_title,
                HIRE_DATE = TO_DATE(:hire_date, 'YYYY-MM-DD')
            WHERE EMPLOYEE_ID = :employee_id
        """, {
            "name": name,
            "phone": phone,
            "email": email,
            "job_title": job_title,
            "hire_date": hire_date,
            "employee_id": employee_id
        })

        connection.commit()

    except:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()


def delete_employee(employee_id):
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            DELETE FROM EMPLOYEES
            WHERE EMPLOYEE_ID = :employee_id
        """, employee_id=employee_id)

        connection.commit()

    except:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()