SELECT l.loan_id,
       m.full_name   AS member_name,
       e.full_name   AS employee_name,
       l.loan_date,
       b.title       AS book_title,
       bc.barcode,
       li.due_date,
       li.return_date,
       li.fine_amount,
       CASE
         WHEN li.return_date IS NOT NULL THEN 'RETURNED'
         WHEN li.due_date < SYSDATE      THEN 'OVERDUE'
         ELSE 'ON LOAN'
       END AS item_state
FROM   loans l
JOIN   members     m  ON m.member_id    = l.member_id
JOIN   employees   e  ON e.employee_id  = l.employee_id
JOIN   loan_items  li ON li.loan_id     = l.loan_id
JOIN   book_copies bc ON bc.copy_id     = li.copy_id
JOIN   books       b  ON b.book_id      = bc.book_id
ORDER  BY l.loan_date DESC, l.loan_id;

SELECT l.loan_id, l.loan_date, b.title, li.due_date, li.return_date, li.fine_amount
FROM   loans l
JOIN   loan_items  li ON li.loan_id = l.loan_id
JOIN   book_copies bc ON bc.copy_id = li.copy_id
JOIN   books       b  ON b.book_id  = bc.book_id
WHERE  l.member_id = :member_id
ORDER  BY l.loan_date DESC;
