-- ============================================================
-- 05_functions.sql | 3 Functions + Return Trigger
-- Member 3 - PL/SQL
--
-- RUN ORDER:
-- 01 -> 02 -> 05 -> 03_views -> 04_procedures
-- ============================================================


-- ============================================================
-- F1: Calculate fine for a late return
-- Daily fine rate = 2 EGP
-- ============================================================

CREATE OR REPLACE FUNCTION f_calculate_fine (
    p_due_date    IN DATE,
    p_return_date IN DATE DEFAULT SYSDATE
) RETURN NUMBER
IS
    c_daily_rate CONSTANT NUMBER := 2;
    v_days       NUMBER;
BEGIN
    IF p_due_date IS NULL THEN
        RETURN 0;
    END IF;

    v_days := TRUNC(NVL(p_return_date, SYSDATE))
              - TRUNC(p_due_date);

    RETURN GREATEST(v_days, 0) * c_daily_rate;
END f_calculate_fine;
/


-- ============================================================
-- F2: Number of AVAILABLE copies of a book
-- ============================================================

CREATE OR REPLACE FUNCTION f_available_copies (
    p_book_id IN NUMBER
) RETURN NUMBER
IS
    v_count NUMBER;
BEGIN
    SELECT COUNT(*)
    INTO v_count
    FROM book_copies
    WHERE book_id = p_book_id
      AND copy_status = 'AVAILABLE';

    RETURN v_count;
END f_available_copies;
/


-- ============================================================
-- F3: Number of OPEN loans of a member
-- ============================================================

CREATE OR REPLACE FUNCTION f_member_active_loans (
    p_member_id IN NUMBER
) RETURN NUMBER
IS
    v_count NUMBER;
BEGIN
    SELECT COUNT(*)
    INTO v_count
    FROM loans
    WHERE member_id = p_member_id
      AND loan_status = 'OPEN';

    RETURN v_count;
END f_member_active_loans;
/


-- ============================================================
-- TRIGGER: Update fine and copy status when a book is returned
-- Uses F_CALCULATE_FINE to avoid repeating the daily rate.
-- ============================================================

CREATE OR REPLACE TRIGGER trg_loan_items_return
BEFORE UPDATE OF return_date ON loan_items
FOR EACH ROW
WHEN (
    NEW.return_date IS NOT NULL
    AND OLD.return_date IS NULL
)
BEGIN

    :NEW.fine_amount :=
        f_calculate_fine(:NEW.due_date, :NEW.return_date);

    UPDATE book_copies
    SET copy_status = 'AVAILABLE'
    WHERE copy_id = :NEW.copy_id;

END;
/


-- ============================================================
-- TESTS
-- Run only after confirming that the sample data exists.
-- ============================================================


-- Test F1: Fine calculation

SELECT
    f_calculate_fine(TRUNC(SYSDATE)-5, TRUNC(SYSDATE)) AS late_5_days,
    f_calculate_fine(TRUNC(SYSDATE), TRUNC(SYSDATE)) AS same_day,
    f_calculate_fine(TRUNC(SYSDATE)+3, TRUNC(SYSDATE)) AS returned_early,
    f_calculate_fine(NULL, SYSDATE) AS null_due
FROM dual;


-- Test F2: Available copies

SELECT
    b.title,
    f_available_copies(b.book_id) AS available
FROM books b
WHERE b.title IN (
    'Clean Code',
    'The Pragmatic Programmer',
    'Cosmos'
);


-- Test F3: Active loans

SELECT
    m.full_name,
    f_member_active_loans(m.member_id) AS open_loans
FROM members m
ORDER BY m.member_id;