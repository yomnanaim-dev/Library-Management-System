-- ============================================================
-- 04_procedures.sql  |  3 Procedures  (Member 3 - PL/SQL)
-- Run AFTER 05_functions.sql and 03_views.sql.
-- Procedures do NOT commit: the caller (Forms / script) decides COMMIT or ROLLBACK.
-- The ID, "copy -> BORROWED" and "fine + copy -> AVAILABLE" steps are done by the
-- triggers from 01_schema.sql, so the logic is not repeated here.
-- Error codes: -20001..-20003 add book | -20010..-20015 borrow | -20020..-20022 return
-- ============================================================

-- P1: add a book after validating title, category and ISBN
CREATE OR REPLACE PROCEDURE p_add_book (
  p_isbn          IN  books.isbn%TYPE,
  p_title         IN  books.title%TYPE,
  p_category_id   IN  books.category_id%TYPE,
  p_publisher     IN  books.publisher%TYPE,
  p_publish_year  IN  books.publish_year%TYPE,
  p_price         IN  books.price%TYPE,
  p_book_id       OUT books.book_id%TYPE
) IS
  v_cnt NUMBER;
BEGIN
  IF TRIM(p_title) IS NULL THEN
    RAISE_APPLICATION_ERROR(-20001, 'Book title is required.');
  END IF;

  SELECT COUNT(*) INTO v_cnt FROM categories WHERE category_id = p_category_id;
  IF v_cnt = 0 THEN
    RAISE_APPLICATION_ERROR(-20002, 'Category ' || p_category_id || ' does not exist.');
  END IF;

  IF p_isbn IS NOT NULL THEN
    SELECT COUNT(*) INTO v_cnt FROM books WHERE isbn = p_isbn;
    IF v_cnt > 0 THEN
      RAISE_APPLICATION_ERROR(-20003, 'ISBN ' || p_isbn || ' already exists.');
    END IF;
  END IF;

  INSERT INTO books (isbn, title, category_id, publisher, publish_year, price)
  VALUES (p_isbn, TRIM(p_title), p_category_id, p_publisher, p_publish_year, p_price)
  RETURNING book_id INTO p_book_id;
END p_add_book;
/

-- P2: borrow one copy (creates the loan + loan item; trigger marks the copy BORROWED)
CREATE OR REPLACE PROCEDURE p_borrow_copy (
  p_member_id     IN  members.member_id%TYPE,
  p_employee_id   IN  employees.employee_id%TYPE,
  p_copy_id       IN  book_copies.copy_id%TYPE,
  p_due_date      IN  DATE,
  p_loan_id       OUT loans.loan_id%TYPE,
  p_loan_item_id  OUT loan_items.loan_item_id%TYPE
) IS
  v_member_status members.member_status%TYPE;
  v_copy_status   book_copies.copy_status%TYPE;
  v_dummy         NUMBER;
  v_due           DATE := TRUNC(NVL(p_due_date, SYSDATE + 14));   -- default: 14 days
BEGIN
  -- member must exist and be ACTIVE
  BEGIN
    SELECT member_status INTO v_member_status FROM members WHERE member_id = p_member_id;
  EXCEPTION WHEN NO_DATA_FOUND THEN
    RAISE_APPLICATION_ERROR(-20010, 'Member ' || p_member_id || ' not found.');
  END;
  IF v_member_status <> 'ACTIVE' THEN
    RAISE_APPLICATION_ERROR(-20011, 'Member ' || p_member_id || ' is not active.');
  END IF;

  -- employee must exist
  BEGIN
    SELECT 1 INTO v_dummy FROM employees WHERE employee_id = p_employee_id;
  EXCEPTION WHEN NO_DATA_FOUND THEN
    RAISE_APPLICATION_ERROR(-20012, 'Employee ' || p_employee_id || ' not found.');
  END;

  -- copy must exist and be AVAILABLE (row is locked to prevent double borrowing)
  BEGIN
    SELECT copy_status INTO v_copy_status FROM book_copies
     WHERE copy_id = p_copy_id FOR UPDATE;
  EXCEPTION WHEN NO_DATA_FOUND THEN
    RAISE_APPLICATION_ERROR(-20013, 'Copy ' || p_copy_id || ' not found.');
  END;
  IF v_copy_status <> 'AVAILABLE' THEN
    RAISE_APPLICATION_ERROR(-20014, 'Copy ' || p_copy_id || ' is not available (' || v_copy_status || ').');
  END IF;

  IF v_due < TRUNC(SYSDATE) THEN
    RAISE_APPLICATION_ERROR(-20015, 'Due date cannot be in the past.');
  END IF;

  INSERT INTO loans (member_id, employee_id, loan_date)
  VALUES (p_member_id, p_employee_id, TRUNC(SYSDATE))
  RETURNING loan_id INTO p_loan_id;

  INSERT INTO loan_items (loan_id, copy_id, due_date)
  VALUES (p_loan_id, p_copy_id, v_due)
  RETURNING loan_item_id INTO p_loan_item_id;
END p_borrow_copy;
/

-- P3: return a copy (trigger computes the fine and sets the copy AVAILABLE)
CREATE OR REPLACE PROCEDURE p_return_copy (
  p_loan_item_id  IN  loan_items.loan_item_id%TYPE,
  p_return_date   IN  DATE DEFAULT NULL,           -- NULL = today
  p_fine          OUT loan_items.fine_amount%TYPE
) IS
  v_loan_id    loans.loan_id%TYPE;
  v_loan_date  loans.loan_date%TYPE;
  v_returned   loan_items.return_date%TYPE;
  v_ret        DATE := TRUNC(NVL(p_return_date, SYSDATE));
BEGIN
  BEGIN
    SELECT li.loan_id, l.loan_date, li.return_date
      INTO v_loan_id, v_loan_date, v_returned
      FROM loan_items li JOIN loans l ON l.loan_id = li.loan_id
     WHERE li.loan_item_id = p_loan_item_id
       FOR UPDATE OF li.return_date;
  EXCEPTION WHEN NO_DATA_FOUND THEN
    RAISE_APPLICATION_ERROR(-20020, 'Loan item ' || p_loan_item_id || ' not found.');
  END;

  IF v_returned IS NOT NULL THEN
    RAISE_APPLICATION_ERROR(-20021, 'Loan item ' || p_loan_item_id || ' was already returned.');
  END IF;
  IF v_ret < TRUNC(v_loan_date) THEN
    RAISE_APPLICATION_ERROR(-20022, 'Return date is before the loan date.');
  END IF;

  UPDATE loan_items SET return_date = v_ret WHERE loan_item_id = p_loan_item_id;

  SELECT fine_amount INTO p_fine FROM loan_items WHERE loan_item_id = p_loan_item_id;

  -- close the loan when all its items are back
  UPDATE loans SET loan_status = 'CLOSED'
   WHERE loan_id = v_loan_id
     AND NOT EXISTS (SELECT 1 FROM loan_items
                      WHERE loan_id = v_loan_id AND return_date IS NULL);
END p_return_copy;
/

-- ======================= TESTS (sample data) ================
-- Run with SET SERVEROUTPUT ON. Everything is rolled back at the end,
-- so the sample data is not changed. Every line should print PASS.
SET SERVEROUTPUT ON
DECLARE
  v_book   NUMBER;  v_cat   NUMBER;  v_sara  NUMBER;  v_laila NUMBER;
  v_mona   NUMBER;  v_copy2 NUMBER;  v_copy3 NUMBER;
  v_loan   NUMBER;  v_item  NUMBER;  v_fine  NUMBER;  v_st VARCHAR2(20);

  PROCEDURE ok(p_name VARCHAR2, p_cond BOOLEAN) IS
  BEGIN DBMS_OUTPUT.PUT_LINE(CASE WHEN p_cond THEN 'PASS  ' ELSE 'FAIL  ' END || p_name); END;
BEGIN
  SAVEPOINT test_start;
  SELECT category_id INTO v_cat   FROM categories  WHERE category_name = 'Science';
  SELECT member_id   INTO v_sara  FROM members     WHERE email = 'sara.hassan@example.com';
  SELECT member_id   INTO v_laila FROM members     WHERE email = 'laila.zaki@example.com';
  SELECT employee_id INTO v_mona  FROM employees   WHERE email = 'mona.hassan@library.com';
  SELECT copy_id     INTO v_copy2 FROM book_copies WHERE barcode = 'LIB-0002';
  SELECT copy_id     INTO v_copy3 FROM book_copies WHERE barcode = 'LIB-0003';

  -- P_ADD_BOOK
  p_add_book('9781234567897','Test Book',v_cat,'Test Publisher',2024,99,v_book);
  ok('P_ADD_BOOK inserts a valid book', v_book IS NOT NULL);
  BEGIN p_add_book('9781234567897','Dup',v_cat,NULL,2024,10,v_book); ok('P_ADD_BOOK duplicate ISBN rejected', FALSE);
  EXCEPTION WHEN OTHERS THEN ok('P_ADD_BOOK duplicate ISBN rejected', SQLCODE = -20003); END;
  BEGIN p_add_book(NULL,'X',99999,NULL,2024,10,v_book); ok('P_ADD_BOOK unknown category rejected', FALSE);
  EXCEPTION WHEN OTHERS THEN ok('P_ADD_BOOK unknown category rejected', SQLCODE = -20002); END;

  -- P_BORROW_COPY
  BEGIN p_borrow_copy(v_laila,v_mona,v_copy2,SYSDATE+7,v_loan,v_item); ok('P_BORROW_COPY inactive member rejected', FALSE);
  EXCEPTION WHEN OTHERS THEN ok('P_BORROW_COPY inactive member rejected', SQLCODE = -20011); END;
  BEGIN p_borrow_copy(v_sara,v_mona,v_copy3,SYSDATE+7,v_loan,v_item); ok('P_BORROW_COPY borrowed copy rejected', FALSE);
  EXCEPTION WHEN OTHERS THEN ok('P_BORROW_COPY borrowed copy rejected', SQLCODE = -20014); END;
  BEGIN p_borrow_copy(v_sara,v_mona,v_copy2,SYSDATE-3,v_loan,v_item); ok('P_BORROW_COPY past due date rejected', FALSE);
  EXCEPTION WHEN OTHERS THEN ok('P_BORROW_COPY past due date rejected', SQLCODE = -20015); END;

  p_borrow_copy(v_sara,v_mona,v_copy2,TRUNC(SYSDATE)+7,v_loan,v_item);
  SELECT copy_status INTO v_st FROM book_copies WHERE copy_id = v_copy2;
  ok('P_BORROW_COPY creates loan + item', v_loan IS NOT NULL AND v_item IS NOT NULL);
  ok('P_BORROW_COPY sets copy to BORROWED', v_st = 'BORROWED');

  -- P_RETURN_COPY: returned 3 days after the due date -> fine = 3 x 2 = 6
  p_return_copy(v_item, TRUNC(SYSDATE)+10, v_fine);
  SELECT copy_status INTO v_st FROM book_copies WHERE copy_id = v_copy2;
  ok('P_RETURN_COPY fine = 6 for 3 late days', v_fine = 6);
  ok('P_RETURN_COPY sets copy to AVAILABLE', v_st = 'AVAILABLE');
  SELECT loan_status INTO v_st FROM loans WHERE loan_id = v_loan;
  ok('P_RETURN_COPY closes the loan', v_st = 'CLOSED');
  BEGIN p_return_copy(v_item, NULL, v_fine); ok('P_RETURN_COPY double return rejected', FALSE);
  EXCEPTION WHEN OTHERS THEN ok('P_RETURN_COPY double return rejected', SQLCODE = -20021); END;

  ROLLBACK TO test_start;
END;
/