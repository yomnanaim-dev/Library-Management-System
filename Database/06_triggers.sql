CREATE SEQUENCE seq_categories   START WITH 1 INCREMENT BY 1 NOCACHE;
CREATE SEQUENCE seq_authors      START WITH 1 INCREMENT BY 1 NOCACHE;
CREATE SEQUENCE seq_members      START WITH 1 INCREMENT BY 1 NOCACHE;
CREATE SEQUENCE seq_employees    START WITH 1 INCREMENT BY 1 NOCACHE;
CREATE SEQUENCE seq_books        START WITH 1 INCREMENT BY 1 NOCACHE;
CREATE SEQUENCE seq_book_copies  START WITH 1 INCREMENT BY 1 NOCACHE;
CREATE SEQUENCE seq_loans        START WITH 1 INCREMENT BY 1 NOCACHE;
CREATE SEQUENCE seq_loan_items   START WITH 1 INCREMENT BY 1 NOCACHE;

CREATE OR REPLACE TRIGGER trg_categories_bi
BEFORE INSERT ON categories
FOR EACH ROW
BEGIN
  IF :NEW.category_id IS NULL THEN
    :NEW.category_id := seq_categories.NEXTVAL;
  END IF;
END;
/

CREATE OR REPLACE TRIGGER trg_authors_bi
BEFORE INSERT ON authors
FOR EACH ROW
BEGIN
  IF :NEW.author_id IS NULL THEN
    :NEW.author_id := seq_authors.NEXTVAL;
  END IF;
END;
/

CREATE OR REPLACE TRIGGER trg_members_bi
BEFORE INSERT ON members
FOR EACH ROW
BEGIN
  IF :NEW.member_id IS NULL THEN
    :NEW.member_id := seq_members.NEXTVAL;
  END IF;
END;
/

CREATE OR REPLACE TRIGGER trg_employees_bi
BEFORE INSERT ON employees
FOR EACH ROW
BEGIN
  IF :NEW.employee_id IS NULL THEN
    :NEW.employee_id := seq_employees.NEXTVAL;
  END IF;
END;
/

CREATE OR REPLACE TRIGGER trg_books_bi
BEFORE INSERT ON books
FOR EACH ROW
BEGIN
  IF :NEW.book_id IS NULL THEN
    :NEW.book_id := seq_books.NEXTVAL;
  END IF;
END;
/

CREATE OR REPLACE TRIGGER trg_book_copies_bi
BEFORE INSERT ON book_copies
FOR EACH ROW
BEGIN
  IF :NEW.copy_id IS NULL THEN
    :NEW.copy_id := seq_book_copies.NEXTVAL;
  END IF;
END;
/

CREATE OR REPLACE TRIGGER trg_loans_bi
BEFORE INSERT ON loans
FOR EACH ROW
BEGIN
  IF :NEW.loan_id IS NULL THEN
    :NEW.loan_id := seq_loans.NEXTVAL;
  END IF;
END;
/

CREATE OR REPLACE TRIGGER trg_loan_items_bi
BEFORE INSERT ON loan_items
FOR EACH ROW
BEGIN
  IF :NEW.loan_item_id IS NULL THEN
    :NEW.loan_item_id := seq_loan_items.NEXTVAL;
  END IF;
END;
/

CREATE OR REPLACE TRIGGER trg_loan_items_borrow
AFTER INSERT ON loan_items
FOR EACH ROW
BEGIN
  UPDATE book_copies
     SET copy_status = 'BORROWED'
   WHERE copy_id = :NEW.copy_id;
END;
/

CREATE OR REPLACE TRIGGER trg_loan_items_return
BEFORE UPDATE OF return_date ON loan_items
FOR EACH ROW
WHEN (NEW.return_date IS NOT NULL AND OLD.return_date IS NULL)
BEGIN
  IF :NEW.return_date > :NEW.due_date THEN
    :NEW.fine_amount := TRUNC(:NEW.return_date - :NEW.due_date) * 2;
  END IF;

  UPDATE book_copies
     SET copy_status = 'AVAILABLE'
   WHERE copy_id = :NEW.copy_id;
END;
/
