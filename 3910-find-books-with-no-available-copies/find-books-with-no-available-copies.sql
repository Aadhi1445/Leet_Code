# Write your MySQL query statement below

WITH borrow_count AS (
    SELECT
        book_id,
        COUNT(*) AS current_borrowers
    FROM borrowing_records
    WHERE return_date IS NULL
    GROUP BY book_id
)

SELECT
    lb.book_id,
    lb.title,
    lb.author,
    lb.genre,
    lb.publication_year,
    bc.current_borrowers
FROM library_books lb
JOIN borrow_count bc
    ON lb.book_id = bc.book_id
WHERE bc.current_borrowers = lb.total_copies
ORDER BY
    bc.current_borrowers DESC,
    lb.title ASC;
