-- ============================================================
-- Small Library Management System - Tables (Oracle)
-- Run this script FIRST, then run the sequences + triggers script.
-- IDs are plain NUMBER columns: they are filled ONLY by
-- seq_* + trg_*_bi triggers (no IDENTITY, no sequences here).
-- ============================================================

-- 1. CATEGORIES
CREATE TABLE categories (
  category_id    NUMBER(10),
  category_name  VARCHAR2(100) NOT NULL,
  description    VARCHAR2(255),
  CONSTRAINT pk_categories      PRIMARY KEY (category_id),
  CONSTRAINT uk_category_name   UNIQUE (category_name)
);

-- 2. AUTHORS
CREATE TABLE authors (
  author_id    NUMBER(10),
  author_name  VARCHAR2(150) NOT NULL,
  country      VARCHAR2(80),
  CONSTRAINT pk_authors PRIMARY KEY (author_id)
);

-- 3. MEMBERS
CREATE TABLE members (
  member_id      NUMBER(10),
  full_name      VARCHAR2(150) NOT NULL,
  phone          VARCHAR2(20),
  email          VARCHAR2(100),
  address        VARCHAR2(255),
  join_date      DATE         DEFAULT SYSDATE   NOT NULL,
  member_status  VARCHAR2(10) DEFAULT 'ACTIVE'  NOT NULL,
  CONSTRAINT pk_members        PRIMARY KEY (member_id),
  CONSTRAINT chk_member_status CHECK (member_status IN ('ACTIVE','INACTIVE'))
);

-- 4. EMPLOYEES
CREATE TABLE employees (
  employee_id  NUMBER(10),
  full_name    VARCHAR2(150) NOT NULL,
  phone        VARCHAR2(20),
  email        VARCHAR2(100),
  job_title    VARCHAR2(80),
  hire_date    DATE DEFAULT SYSDATE NOT NULL,
  CONSTRAINT pk_employees PRIMARY KEY (employee_id)
);

-- 5. BOOKS
CREATE TABLE books (
  book_id       NUMBER(10),
  isbn          VARCHAR2(20),
  title         VARCHAR2(255) NOT NULL,
  category_id   NUMBER(10)    NOT NULL,
  publisher     VARCHAR2(150),
  publish_year  NUMBER(4),
  price         NUMBER(8,2),
  CONSTRAINT pk_books          PRIMARY KEY (book_id),
  CONSTRAINT uk_books_isbn     UNIQUE (isbn),
  CONSTRAINT fk_books_category FOREIGN KEY (category_id) REFERENCES categories (category_id),
  CONSTRAINT chk_publish_year  CHECK (publish_year BETWEEN 1000 AND 2100),
  CONSTRAINT chk_book_price    CHECK (price >= 0)
);

-- 6. BOOK_AUTHORS (junction: BOOKS M:N AUTHORS)
CREATE TABLE book_authors (
  book_id    NUMBER(10),
  author_id  NUMBER(10),
  CONSTRAINT pk_book_authors PRIMARY KEY (book_id, author_id),
  CONSTRAINT fk_ba_book      FOREIGN KEY (book_id)   REFERENCES books (book_id),
  CONSTRAINT fk_ba_author    FOREIGN KEY (author_id) REFERENCES authors (author_id)
);

-- 7. BOOK_COPIES
CREATE TABLE book_copies (
  copy_id           NUMBER(10),
  book_id           NUMBER(10)   NOT NULL,
  barcode           VARCHAR2(30) NOT NULL,
  copy_status       VARCHAR2(15) DEFAULT 'AVAILABLE' NOT NULL,
  acquisition_date  DATE,
  CONSTRAINT pk_book_copies    PRIMARY KEY (copy_id),
  CONSTRAINT uk_copy_barcode   UNIQUE (barcode),
  CONSTRAINT fk_copy_book      FOREIGN KEY (book_id) REFERENCES books (book_id),
  CONSTRAINT chk_copy_status   CHECK (copy_status IN ('AVAILABLE','BORROWED','LOST','DAMAGED'))
);

-- 8. LOANS
CREATE TABLE loans (
  loan_id      NUMBER(10),
  member_id    NUMBER(10)   NOT NULL,
  employee_id  NUMBER(10)   NOT NULL,
  loan_date    DATE         DEFAULT SYSDATE NOT NULL,
  loan_status  VARCHAR2(15) DEFAULT 'OPEN'  NOT NULL,
  CONSTRAINT pk_loans          PRIMARY KEY (loan_id),
  CONSTRAINT fk_loan_member    FOREIGN KEY (member_id)   REFERENCES members (member_id),
  CONSTRAINT fk_loan_employee  FOREIGN KEY (employee_id) REFERENCES employees (employee_id),
  CONSTRAINT chk_loan_status   CHECK (loan_status IN ('OPEN','CLOSED'))
);

-- 9. LOAN_ITEMS
CREATE TABLE loan_items (
  loan_item_id  NUMBER(10),
  loan_id       NUMBER(10) NOT NULL,
  copy_id       NUMBER(10) NOT NULL,
  due_date      DATE       NOT NULL,
  return_date   DATE,
  fine_amount   NUMBER(8,2) DEFAULT 0,
  CONSTRAINT pk_loan_items     PRIMARY KEY (loan_item_id),
  CONSTRAINT fk_li_loan        FOREIGN KEY (loan_id) REFERENCES loans (loan_id),
  CONSTRAINT fk_li_copy        FOREIGN KEY (copy_id) REFERENCES book_copies (copy_id),
  CONSTRAINT chk_fine_amount   CHECK (fine_amount >= 0)
);

-- Indexes on foreign keys (faster joins and FK checks)
CREATE INDEX idx_books_category   ON books (category_id);
CREATE INDEX idx_ba_author        ON book_authors (author_id);
CREATE INDEX idx_copies_book      ON book_copies (book_id);
CREATE INDEX idx_loans_member     ON loans (member_id);
CREATE INDEX idx_loans_employee   ON loans (employee_id);
CREATE INDEX idx_li_loan          ON loan_items (loan_id);
CREATE INDEX idx_li_copy          ON loan_items (copy_id);