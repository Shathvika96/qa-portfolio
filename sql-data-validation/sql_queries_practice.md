# SQL Query Practice

**Project:** SQL Data Validation  
**Practice tables:** `Customers` and `Orders`  
**Purpose:** Demonstrate SQL query-writing practice for QA learning.

> **Important:** The table structures and records below are illustrative examples used to practise writing SQL. These queries have not been executed against an actual database, so no execution results are claimed.

## 1. Sample Table Structures

### Customers

| customer_id | customer_name | city |
|---:|---|---|
| 1 | John | Toronto |
| 2 | Sarah | Mississauga |
| 3 | David | Brampton |
| 4 | Emma | Toronto |
| 5 | Michael | Ottawa |

### Orders

| order_id | customer_id | amount |
|---:|---:|---:|
| 101 | 1 | 250 |
| 102 | 2 | 150 |
| 103 | 1 | 300 |
| 104 | 3 | 200 |
| 105 | 4 | 400 |

The `customer_id` in `Orders` represents the customer associated with each order.

## 2. SELECT and WHERE

### Query 1 — Retrieve all customer records

```sql
SELECT *
FROM Customers;
```

**Purpose:** Retrieves all columns and rows from the `Customers` table.

### Query 2 — Retrieve specific columns

```sql
SELECT customer_name, city
FROM Customers;
```

**Purpose:** Retrieves only customer names and cities.

### Query 3 — Filter customers by city

```sql
SELECT *
FROM Customers
WHERE city = 'Toronto';
```

**Purpose:** Retrieves customers whose city is Toronto.

### Query 4 — Filter orders by amount

```sql
SELECT *
FROM Orders
WHERE amount > 200;
```

**Purpose:** Retrieves orders with an amount greater than 200.

### Query 5 — Combine multiple conditions

```sql
SELECT *
FROM Orders
WHERE amount > 200
  AND customer_id = 1;
```

**Purpose:** Retrieves orders greater than 200 that belong to customer ID 1.

## 3. Aggregate Functions

### Query 6 — Count all customers

```sql
SELECT COUNT(*) AS total_customers
FROM Customers;
```

**Purpose:** Counts the number of customer records.

### Query 7 — Calculate the total order amount

```sql
SELECT SUM(amount) AS total_order_amount
FROM Orders;
```

**Purpose:** Calculates the sum of all order amounts.

### Query 8 — Calculate the average order amount

```sql
SELECT AVG(amount) AS average_order_amount
FROM Orders;
```

**Purpose:** Calculates the average value of orders.

### Query 9 — Find the highest order amount

```sql
SELECT MAX(amount) AS highest_order
FROM Orders;
```

**Purpose:** Returns the largest order amount.

### Query 10 — Find the lowest order amount

```sql
SELECT MIN(amount) AS lowest_order
FROM Orders;
```

**Purpose:** Returns the smallest order amount.

## 4. GROUP BY and HAVING

### Query 11 — Count customers by city

```sql
SELECT city, COUNT(*) AS customer_count
FROM Customers
GROUP BY city;
```

**Purpose:** Groups customers by city and counts the customers in each city.

### Query 12 — Calculate total orders by customer

```sql
SELECT customer_id, SUM(amount) AS total_amount
FROM Orders
GROUP BY customer_id;
```

**Purpose:** Groups orders by customer ID and calculates each customer's total order amount.

### Query 13 — Filter grouped results using HAVING

```sql
SELECT customer_id, SUM(amount) AS total_amount
FROM Orders
GROUP BY customer_id
HAVING SUM(amount) > 300;
```

**Purpose:** Returns customers whose combined order amount is greater than 300.

## 5. JOIN Operations

### Query 14 — INNER JOIN

```sql
SELECT
    Customers.customer_id,
    Customers.customer_name,
    Orders.order_id,
    Orders.amount
FROM Customers
INNER JOIN Orders
    ON Customers.customer_id = Orders.customer_id;
```

**Purpose:** Returns customers who have matching orders, combining customer and order information.

### Query 15 — LEFT JOIN

```sql
SELECT
    Customers.customer_id,
    Customers.customer_name,
    Orders.order_id,
    Orders.amount
FROM Customers
LEFT JOIN Orders
    ON Customers.customer_id = Orders.customer_id;
```

**Purpose:** Returns all customers, including customers without matching orders. Order columns are `NULL` when no matching order exists.

## 6. QA Relevance

These query patterns can support QA activities such as:
- Checking whether expected records exist.
- Counting records that meet a condition.
- Comparing totals and aggregated values.
- Finding customers with or without related orders.
- Investigating missing or inconsistent relationships between records.

## 7. Practice Status and Limitations

The queries in this document represent SQL query-writing practice using illustrative table structures and sample data.

- Query concepts covered: `SELECT`, `WHERE`, aggregate functions, `GROUP BY`, `HAVING`, `INNER JOIN`, and `LEFT JOIN`.
- Database connection: Not yet completed.
- Execution against an actual database: Not yet completed.
- Production database validation: Not performed.

## Disclaimer

This is an independent learning document created for QA portfolio demonstration. The sample data is fictional and is not sourced from a real customer or production database.
