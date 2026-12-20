# Write your MySQL query statement below
select Date_Format(trans_date, '%Y-%m') AS month , country,
count(id) AS trans_count,
sum(state= 'approved') AS approved_count,
sum(Amount) AS trans_total_amount,
sum(if(state = 'approved',amount,0)) AS approved_total_amount 
from
Transactions
group by month , country;