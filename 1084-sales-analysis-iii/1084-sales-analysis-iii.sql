# Write your MySQL query statement below
-- select p.product_id ,p.product_name
-- from 
-- Product p join Sales s
-- on p.product_id = s.product_id 
-- order by p.product_id , p.product_name
-- HAVING
--     MIN(s.sale_date) >= '2019-01-01'
--     AND MAX(s.sale_date) <= '2019-03-31';

SELECT
    p.product_id,
    p.product_name
FROM Product AS p
JOIN Sales AS s
    ON p.product_id = s.product_id
GROUP BY
    p.product_id,
    p.product_name
HAVING
    MIN(s.sale_date) >= '2019-01-01'
    AND MAX(s.sale_date) <= '2019-03-31';