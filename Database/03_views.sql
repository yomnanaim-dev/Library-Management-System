-- ============================================================
-- 03_views.sql  |  3 Views  (Member 3 - PL/SQL)
-- Run AFTER 05_functions.sql (views call f_available_copies / f_calculate_fine)
-- ============================================================

-- V1: books with category, authors and number of available copies (book search)
CREATE OR REPLACE VIEW v_available_books AS
SELECT b.book_id,
       b.isbn,
       b.title,
       c.category_name,
       (SELECT LISTAGG(a.author_name, ', ') WITHIN GROUP (ORDER BY a.author_name)
          FROM book_authors ba
          JOIN authors a ON a.author_id = ba.author_id
         WHERE ba.book_id = b.book_id)            AS authors,
       (SELECT COUNT(*) FROM book_copies bc
         WHERE bc.book_id = b.book_id)            AS total_copies,
       f_available_copies(b.book_id)              AS available_copies
  FROM books b
  JOIN categories c ON c.category_id = b.category_id;

-- V2: current (not yet returned) loan items
CREATE OR REPLACE VIEW v_active_loans AS
SELECT l.loan_id,
       li.loan_item_id,
       m.member_id,
       m.full_name     AS member_name,
       b.title         AS book_title,
       bc.copy_id,
       bc.barcode,
       l.loan_date,
       li.due_date,
       li.return_date,
       CASE WHEN li.due_date < TRUNC(SYSDATE) THEN 'OVERDUE' ELSE 'ON TIME' END AS due_status
  FROM loan_items li
  JOIN loans        l  ON l.loan_id    = li.loan_id
  JOIN members      m  ON m.member_id  = l.member_id
  JOIN book_copies  bc ON bc.copy_id   = li.copy_id
  JOIN books        b  ON b.book_id    = bc.book_id
 WHERE li.return_date IS NULL;

-- V3: overdue items with overdue days and the fine due until today
CREATE OR REPLACE VIEW v_overdue_loans AS
SELECT l.loan_id,
       li.loan_item_id,
       m.member_id,
       m.full_name     AS member_name,
       m.phone,
       b.title         AS book_title,
       bc.barcode,
       li.due_date,
       TRUNC(SYSDATE) - TRUNC(li.due_date)       AS overdue_days,
       f_calculate_fine(li.due_date, SYSDATE)    AS fine_due
  FROM loan_items li
  JOIN loans        l  ON l.loan_id    = li.loan_id
  JOIN members      m  ON m.member_id  = l.member_id
  JOIN book_copies  bc ON bc.copy_id   = li.copy_id
  JOIN books        b  ON b.book_id    = bc.book_id
 WHERE li.return_date IS NULL
   AND li.due_date < TRUNC(SYSDATE);

-- ======================= TESTS (sample data) ================
SELECT title, category_name, authors, total_copies, available_copies
  FROM v_available_books ORDER BY title;
-- 12 rows. available_copies: Clean Code 2, Database System Concepts 2, Palace Walk 2,
-- Utopia 2, A Brief History of Time 2, Sapiens 2; all others 0.
-- Database System Concepts shows 3 authors in one cell.

SELECT member_name, book_title, barcode, due_date, due_status FROM v_active_loans ORDER BY loan_id;
-- 6 rows; only LIB-0003 (Nour El-Din Samir, The Pragmatic Programmer) is OVERDUE.

SELECT member_name, book_title, overdue_days, fine_due FROM v_overdue_loans;
-- 1 row: Nour El-Din Samir | The Pragmatic Programmer | 6 | 12