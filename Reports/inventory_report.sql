SELECT b.book_id,
       b.isbn,
       b.title,
       c.category_name,
       (SELECT LISTAGG(a.author_name, ', ') WITHIN GROUP (ORDER BY a.author_name)
          FROM book_authors ba
          JOIN authors a ON a.author_id = ba.author_id
         WHERE ba.book_id = b.book_id)                          AS authors,
       COUNT(bc.copy_id)                                        AS total_copies,
       COUNT(CASE WHEN bc.copy_status = 'AVAILABLE' THEN 1 END) AS available_copies,
       COUNT(CASE WHEN bc.copy_status = 'BORROWED'  THEN 1 END) AS borrowed_copies,
       COUNT(CASE WHEN bc.copy_status = 'LOST'      THEN 1 END) AS lost_copies,
       COUNT(CASE WHEN bc.copy_status = 'DAMAGED'   THEN 1 END) AS damaged_copies
FROM   books b
JOIN   categories c   ON c.category_id = b.category_id
LEFT JOIN book_copies bc ON bc.book_id = b.book_id
GROUP  BY b.book_id, b.isbn, b.title, c.category_name
ORDER  BY c.category_name, b.title;

SELECT c.category_name,
       COUNT(DISTINCT b.book_id) AS titles,
       COUNT(bc.copy_id)         AS total_copies,
       COUNT(CASE WHEN bc.copy_status = 'AVAILABLE' THEN 1 END) AS available_copies
FROM   categories c
LEFT JOIN books b        ON b.category_id = c.category_id
LEFT JOIN book_copies bc ON bc.book_id    = b.book_id
GROUP  BY c.category_name
ORDER  BY c.category_name;
