-- ============================================================
-- 02_sample_data.sql  |  Realistic sample data
-- Run AFTER 01_schema.sql, on empty tables.
-- IDs are NOT inserted: the seq_* triggers generate them, and
-- every FK is resolved by name/email/barcode (no hard-coded IDs).
-- Dates are relative to today, so open/overdue loans stay realistic.
-- ISBNs/publishers are sample values.
-- ============================================================

-- ---------- CATEGORIES (6) ----------
INSERT INTO categories (category_name, description) VALUES ('Computer Science',  'Programming, databases and software engineering');
INSERT INTO categories (category_name, description) VALUES ('Arabic Literature', 'Novels and stories by Arabic authors');
INSERT INTO categories (category_name, description) VALUES ('Science',           'Physics, astronomy and popular science');
INSERT INTO categories (category_name, description) VALUES ('History',           'World history and human civilization');
INSERT INTO categories (category_name, description) VALUES ('Self Development',  'Habits, productivity and personal growth');
INSERT INTO categories (category_name, description) VALUES ('Children',          'Books for kids and young readers');

-- ---------- AUTHORS (14) ----------
INSERT INTO authors (author_name, country) VALUES ('Robert C. Martin',            'USA');
INSERT INTO authors (author_name, country) VALUES ('Andrew Hunt',                 'USA');
INSERT INTO authors (author_name, country) VALUES ('David Thomas',                'UK');
INSERT INTO authors (author_name, country) VALUES ('Abraham Silberschatz',        'USA');
INSERT INTO authors (author_name, country) VALUES ('Henry F. Korth',              'USA');
INSERT INTO authors (author_name, country) VALUES ('S. Sudarshan',                'India');
INSERT INTO authors (author_name, country) VALUES ('Naguib Mahfouz',              'Egypt');
INSERT INTO authors (author_name, country) VALUES ('Taha Hussein',                'Egypt');
INSERT INTO authors (author_name, country) VALUES ('Ahmed Khaled Tawfik',         'Egypt');
INSERT INTO authors (author_name, country) VALUES ('Stephen Hawking',             'UK');
INSERT INTO authors (author_name, country) VALUES ('Carl Sagan',                  'USA');
INSERT INTO authors (author_name, country) VALUES ('Yuval Noah Harari',           'Israel');
INSERT INTO authors (author_name, country) VALUES ('James Clear',                 'USA');
INSERT INTO authors (author_name, country) VALUES ('Antoine de Saint-Exupery',    'France');

-- ---------- MEMBERS (8) ----------
INSERT INTO members (full_name, phone, email, address, join_date, member_status) VALUES ('Ahmed Mohamed Ali',   '01012345678', 'ahmed.ali@example.com',     'Shibin El Kom, Menoufia', DATE '2025-09-01', 'ACTIVE');
INSERT INTO members (full_name, phone, email, address, join_date, member_status) VALUES ('Sara Mahmoud Hassan', '01123456789', 'sara.hassan@example.com',   'Nasr City, Cairo',        DATE '2025-09-15', 'ACTIVE');
INSERT INTO members (full_name, phone, email, address, join_date, member_status) VALUES ('Omar Khaled Fathy',   '01234567890', 'omar.fathy@example.com',    'Tanta, Gharbia',          DATE '2025-10-03', 'ACTIVE');
INSERT INTO members (full_name, phone, email, address, join_date, member_status) VALUES ('Nour El-Din Samir',   '01098765432', 'nour.samir@example.com',    'Giza, Giza',              DATE '2025-11-20', 'ACTIVE');
INSERT INTO members (full_name, phone, email, address, join_date, member_status) VALUES ('Youssef Adel Mostafa','01555443322', 'youssef.adel@example.com',   'Smouha, Alexandria',      DATE '2026-01-10', 'ACTIVE');
INSERT INTO members (full_name, phone, email, address, join_date, member_status) VALUES ('Hana Ibrahim Salem',  '01166778899', 'hana.salem@example.com',    'Menouf, Menoufia',        DATE '2026-02-05', 'ACTIVE');
INSERT INTO members (full_name, phone, email, address, join_date, member_status) VALUES ('Mahmoud Tarek Nasr',  '01277889900', 'mahmoud.nasr@example.com',  'Mansoura, Dakahlia',      DATE '2026-03-18', 'ACTIVE');
INSERT INTO members (full_name, phone, email, address, join_date, member_status) VALUES ('Laila Fouad Zaki',    '01088990011', 'laila.zaki@example.com',    'Heliopolis, Cairo',       DATE '2025-06-12', 'INACTIVE');

-- ---------- EMPLOYEES (4) ----------
INSERT INTO employees (full_name, phone, email, job_title, hire_date) VALUES ('Mona Hassan',   '01011112222', 'mona.hassan@library.com',   'Head Librarian',      DATE '2023-02-01');
INSERT INTO employees (full_name, phone, email, job_title, hire_date) VALUES ('Khaled Ibrahim','01122223333', 'khaled.ibrahim@library.com','Librarian',           DATE '2024-05-15');
INSERT INTO employees (full_name, phone, email, job_title, hire_date) VALUES ('Reem Adel',     '01233334444', 'reem.adel@library.com',     'Assistant Librarian', DATE '2025-03-10');
INSERT INTO employees (full_name, phone, email, job_title, hire_date) VALUES ('Tarek Saleh',   '01544445555', 'tarek.saleh@library.com',   'Library Manager',     DATE '2022-01-05');

-- ---------- BOOKS (12) ----------
INSERT INTO books (isbn, title, category_id, publisher, publish_year, price) VALUES ('9780132350884','Clean Code',                  (SELECT category_id FROM categories WHERE category_name='Computer Science'),  'Prentice Hall',       2008, 450);
INSERT INTO books (isbn, title, category_id, publisher, publish_year, price) VALUES ('9780135957059','The Pragmatic Programmer',     (SELECT category_id FROM categories WHERE category_name='Computer Science'),  'Addison-Wesley',      2019, 520);
INSERT INTO books (isbn, title, category_id, publisher, publish_year, price) VALUES ('9780078022159','Database System Concepts',   (SELECT category_id FROM categories WHERE category_name='Computer Science'),  'McGraw-Hill',         2019, 700);
INSERT INTO books (isbn, title, category_id, publisher, publish_year, price) VALUES ('9780385264662','Palace Walk',               (SELECT category_id FROM categories WHERE category_name='Arabic Literature'), 'Anchor Books',        1990, 180);
INSERT INTO books (isbn, title, category_id, publisher, publish_year, price) VALUES ('9789770900011','The Days',                  (SELECT category_id FROM categories WHERE category_name='Arabic Literature'), 'Dar El Maaref',       1929, 130);
INSERT INTO books (isbn, title, category_id, publisher, publish_year, price) VALUES ('9789771440123','Utopia',                    (SELECT category_id FROM categories WHERE category_name='Arabic Literature'), 'Rose Al Youssef',     2008, 150);
INSERT INTO books (isbn, title, category_id, publisher, publish_year, price) VALUES ('9780553380163','A Brief History of Time',    (SELECT category_id FROM categories WHERE category_name='Science'),           'Bantam Books',        1998, 220);
INSERT INTO books (isbn, title, category_id, publisher, publish_year, price) VALUES ('9780345539434','Cosmos',                   (SELECT category_id FROM categories WHERE category_name='Science'),           'Ballantine Books',    2013, 260);
INSERT INTO books (isbn, title, category_id, publisher, publish_year, price) VALUES ('9780062316097','Sapiens',                  (SELECT category_id FROM categories WHERE category_name='History'),           'Harper',              2015, 380);
INSERT INTO books (isbn, title, category_id, publisher, publish_year, price) VALUES ('9781910701874','Homo Deus',                (SELECT category_id FROM categories WHERE category_name='History'),           'Harvill Secker',      2016, 400);
INSERT INTO books (isbn, title, category_id, publisher, publish_year, price) VALUES ('9780735211292','Atomic Habits',            (SELECT category_id FROM categories WHERE category_name='Self Development'),  'Avery',               2018, 300);
INSERT INTO books (isbn, title, category_id, publisher, publish_year, price) VALUES ('9780156012195','The Little Prince',        (SELECT category_id FROM categories WHERE category_name='Children'),          'Harcourt',            2000, 120);

-- ---------- BOOK_AUTHORS (15 links) ----------
INSERT INTO book_authors (book_id, author_id)
SELECT b.book_id, a.author_id FROM books b JOIN authors a ON
  (b.title='Clean Code'                  AND a.author_name='Robert C. Martin') OR
  (b.title='The Pragmatic Programmer'    AND a.author_name IN ('Andrew Hunt','David Thomas')) OR
  (b.title='Database System Concepts'    AND a.author_name IN ('Abraham Silberschatz','Henry F. Korth','S. Sudarshan')) OR
  (b.title='Palace Walk'                 AND a.author_name='Naguib Mahfouz') OR
  (b.title='The Days'                    AND a.author_name='Taha Hussein') OR
  (b.title='Utopia'                      AND a.author_name='Ahmed Khaled Tawfik') OR
  (b.title='A Brief History of Time'     AND a.author_name='Stephen Hawking') OR
  (b.title='Cosmos'                      AND a.author_name='Carl Sagan') OR
  (b.title IN ('Sapiens','Homo Deus')    AND a.author_name='Yuval Noah Harari') OR
  (b.title='Atomic Habits'               AND a.author_name='James Clear') OR
  (b.title='The Little Prince'           AND a.author_name='Antoine de Saint-Exupery');

-- ---------- BOOK_COPIES (20) ----------
INSERT INTO book_copies (book_id, barcode, copy_status, acquisition_date) VALUES ((SELECT book_id FROM books WHERE title='Clean Code'),               'LIB-0001','AVAILABLE', DATE '2024-01-10');
INSERT INTO book_copies (book_id, barcode, copy_status, acquisition_date) VALUES ((SELECT book_id FROM books WHERE title='Clean Code'),               'LIB-0002','AVAILABLE', DATE '2024-01-10');
INSERT INTO book_copies (book_id, barcode, copy_status, acquisition_date) VALUES ((SELECT book_id FROM books WHERE title='The Pragmatic Programmer'), 'LIB-0003','AVAILABLE', DATE '2024-03-05');
INSERT INTO book_copies (book_id, barcode, copy_status, acquisition_date) VALUES ((SELECT book_id FROM books WHERE title='The Pragmatic Programmer'), 'LIB-0004','AVAILABLE', DATE '2024-03-05');
INSERT INTO book_copies (book_id, barcode, copy_status, acquisition_date) VALUES ((SELECT book_id FROM books WHERE title='Database System Concepts'), 'LIB-0005','AVAILABLE', DATE '2024-06-20');
INSERT INTO book_copies (book_id, barcode, copy_status, acquisition_date) VALUES ((SELECT book_id FROM books WHERE title='Database System Concepts'), 'LIB-0006','AVAILABLE', DATE '2024-06-20');
INSERT INTO book_copies (book_id, barcode, copy_status, acquisition_date) VALUES ((SELECT book_id FROM books WHERE title='Palace Walk'),             'LIB-0007','AVAILABLE', DATE '2023-09-12');
INSERT INTO book_copies (book_id, barcode, copy_status, acquisition_date) VALUES ((SELECT book_id FROM books WHERE title='Palace Walk'),             'LIB-0008','AVAILABLE', DATE '2023-09-12');
INSERT INTO book_copies (book_id, barcode, copy_status, acquisition_date) VALUES ((SELECT book_id FROM books WHERE title='The Days'),                'LIB-0009','AVAILABLE', DATE '2023-09-12');
INSERT INTO book_copies (book_id, barcode, copy_status, acquisition_date) VALUES ((SELECT book_id FROM books WHERE title='Utopia'),                  'LIB-0010','AVAILABLE', DATE '2024-02-18');
INSERT INTO book_copies (book_id, barcode, copy_status, acquisition_date) VALUES ((SELECT book_id FROM books WHERE title='Utopia'),                  'LIB-0011','AVAILABLE', DATE '2024-02-18');
INSERT INTO book_copies (book_id, barcode, copy_status, acquisition_date) VALUES ((SELECT book_id FROM books WHERE title='A Brief History of Time'),  'LIB-0012','AVAILABLE', DATE '2024-04-01');
INSERT INTO book_copies (book_id, barcode, copy_status, acquisition_date) VALUES ((SELECT book_id FROM books WHERE title='A Brief History of Time'),  'LIB-0013','AVAILABLE', DATE '2024-04-01');
INSERT INTO book_copies (book_id, barcode, copy_status, acquisition_date) VALUES ((SELECT book_id FROM books WHERE title='Sapiens'),                 'LIB-0014','AVAILABLE', DATE '2025-01-15');
INSERT INTO book_copies (book_id, barcode, copy_status, acquisition_date) VALUES ((SELECT book_id FROM books WHERE title='Sapiens'),                 'LIB-0015','AVAILABLE', DATE '2025-01-15');
INSERT INTO book_copies (book_id, barcode, copy_status, acquisition_date) VALUES ((SELECT book_id FROM books WHERE title='Atomic Habits'),           'LIB-0016','AVAILABLE', DATE '2025-02-20');
INSERT INTO book_copies (book_id, barcode, copy_status, acquisition_date) VALUES ((SELECT book_id FROM books WHERE title='The Little Prince'),       'LIB-0017','AVAILABLE', DATE '2023-11-05');
INSERT INTO book_copies (book_id, barcode, copy_status, acquisition_date) VALUES ((SELECT book_id FROM books WHERE title='The Little Prince'),       'LIB-0018','DAMAGED',   DATE '2023-11-05');
INSERT INTO book_copies (book_id, barcode, copy_status, acquisition_date) VALUES ((SELECT book_id FROM books WHERE title='Cosmos'),                  'LIB-0019','LOST',      DATE '2024-08-09');
INSERT INTO book_copies (book_id, barcode, copy_status, acquisition_date) VALUES ((SELECT book_id FROM books WHERE title='Homo Deus'),               'LIB-0020','AVAILABLE', DATE '2025-05-30');

-- ---------- LOANS + LOAN_ITEMS (8 loans, 11 items) ----------
-- Loan period = 14 days. Items are inserted open (copy -> BORROWED by trigger),
-- then returned with UPDATE so the return trigger computes the fine (2 per late day)
-- and frees the copy.
DECLARE
  v_loan loans.loan_id%TYPE;

  PROCEDURE new_loan(p_member VARCHAR2, p_emp VARCHAR2, p_days_ago NUMBER) IS
  BEGIN
    INSERT INTO loans (member_id, employee_id, loan_date)
    VALUES ((SELECT member_id   FROM members   WHERE email = p_member),
            (SELECT employee_id FROM employees WHERE email = p_emp),
            TRUNC(SYSDATE) - p_days_ago)
    RETURNING loan_id INTO v_loan;
  END;

  -- p_due / p_ret = days from today (negative = past); p_ret NULL = not returned
  PROCEDURE add_item(p_barcode VARCHAR2, p_due NUMBER, p_ret NUMBER DEFAULT NULL) IS
    v_copy book_copies.copy_id%TYPE;
  BEGIN
    SELECT copy_id INTO v_copy FROM book_copies WHERE barcode = p_barcode;
    INSERT INTO loan_items (loan_id, copy_id, due_date)
    VALUES (v_loan, v_copy, TRUNC(SYSDATE) + p_due);
    IF p_ret IS NOT NULL THEN
      UPDATE loan_items
         SET return_date = TRUNC(SYSDATE) + p_ret
       WHERE loan_id = v_loan AND copy_id = v_copy;
    END IF;
  END;
BEGIN
  -- L1: returned (one on time, one 4 days late -> fine 8)
  new_loan('ahmed.ali@example.com','mona.hassan@library.com', 40);
  add_item('LIB-0001', -26, -28);
  add_item('LIB-0005', -26, -22);

  -- L2: returned 1 day late -> fine 2
  new_loan('sara.hassan@example.com','mona.hassan@library.com', 35);
  add_item('LIB-0007', -21, -20);

  -- L3: returned (on time + 6 days late -> fine 12)
  new_loan('omar.fathy@example.com','khaled.ibrahim@library.com', 30);
  add_item('LIB-0012', -16, -16);
  add_item('LIB-0014', -16, -10);

  -- L4: OVERDUE, not returned (due 6 days ago)
  new_loan('nour.samir@example.com','mona.hassan@library.com', 20);
  add_item('LIB-0003', -6);

  -- L5: open, 2 books
  new_loan('youssef.adel@example.com','khaled.ibrahim@library.com', 12);
  add_item('LIB-0009',  2);
  add_item('LIB-0016',  2);

  -- L6: open
  new_loan('hana.salem@example.com','mona.hassan@library.com', 8);
  add_item('LIB-0017',  6);

  -- L7: open
  new_loan('mahmoud.nasr@example.com','khaled.ibrahim@library.com', 5);
  add_item('LIB-0020',  9);

  -- L8: open (a repeat borrower)
  new_loan('ahmed.ali@example.com','mona.hassan@library.com', 3);
  add_item('LIB-0004', 11);

  -- Close every loan whose items are all returned
  UPDATE loans l
     SET loan_status = 'CLOSED'
   WHERE NOT EXISTS (SELECT 1 FROM loan_items i
                      WHERE i.loan_id = l.loan_id AND i.return_date IS NULL);
END;
/

COMMIT;

-- ---------- Quick check ----------
-- SELECT 'categories' t, COUNT(*) FROM categories UNION ALL SELECT 'authors', COUNT(*) FROM authors
-- UNION ALL SELECT 'members', COUNT(*) FROM members UNION ALL SELECT 'employees', COUNT(*) FROM employees
-- UNION ALL SELECT 'books', COUNT(*) FROM books UNION ALL SELECT 'book_authors', COUNT(*) FROM book_authors
-- UNION ALL SELECT 'book_copies', COUNT(*) FROM book_copies UNION ALL SELECT 'loans', COUNT(*) FROM loans
-- UNION ALL SELECT 'loan_items', COUNT(*) FROM loan_items;