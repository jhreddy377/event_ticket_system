CREATE TABLE sales (
    ticket_id INT ,
    trans_date DATE,
    event_id INT,
    event_name VARCHAR(50),
    event_date DATE,
    event_type VARCHAR(10),
    event_city VARCHAR(20),
    customer_id INT,
    price DECIMAL(10, 2),
    num_tickets INT
);

select * from springdb.sales;

#top selling events in the past month

SELECT
    event_name,
    SUM(num_tickets) AS total_tickets
FROM sales
WHERE event_date >= DATE_SUB(CURDATE(), INTERVAL 1 MONTH)
GROUP BY event_name
ORDER BY total_tickets DESC;


##top selling events in the past month
SELECT
    event_name,
    SUM(num_tickets) AS total_tickets
FROM sales
WHERE event_date BETWEEN '2020-08-01' AND '2020-09-01'
GROUP BY event_name
ORDER BY total_tickets DESC;

###top selling events 
SELECT event_name, SUM(num_tickets) AS total_tickets
FROM sales
GROUP BY event_name
ORDER BY total_tickets DESC;

truncate table springdb.sales;