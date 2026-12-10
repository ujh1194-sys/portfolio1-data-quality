-- SQLite: each SELECT returns violating source row numbers.
-- Format conversion shared with Python. SQL checks rules, not parsing.
-- DQ-01 order_id NULL
SELECT row_no FROM orders WHERE order_id IS NULL ORDER BY row_no;

-- DQ-02 order_id 중복
SELECT row_no FROM orders WHERE order_id IN (SELECT order_id FROM orders WHERE order_id IS NOT NULL GROUP BY order_id HAVING COUNT(*) > 1) ORDER BY row_no;

-- DQ-03 customer_id NULL
SELECT row_no FROM orders WHERE customer_id IS NULL ORDER BY row_no;

-- DQ-04 status 허용값 위반
SELECT row_no FROM orders WHERE status IS NULL OR status NOT IN ('completed','cancelled','pending') ORDER BY row_no;

-- DQ-05 amount NULL
SELECT row_no FROM orders WHERE amount_raw IS NULL ORDER BY row_no;

-- DQ-06 amount 0 이하
SELECT row_no FROM orders WHERE amount_number <= 0 ORDER BY row_no;

-- DQ-07 payment_method 허용값 위반
SELECT row_no FROM orders WHERE payment_method IS NULL OR payment_method NOT IN ('card','bank_transfer','kakao_pay') ORDER BY row_no;

-- DQ-08 미래 order_date
SELECT row_no FROM orders WHERE order_date_parsed > '2026-09-21 00:00:00' ORDER BY row_no;

-- DQ-09 updated_at 시간 순서 위반
SELECT row_no FROM orders WHERE updated_at_parsed < order_date_parsed ORDER BY row_no;

-- DQ-10 amount 형식 오류
SELECT row_no FROM orders WHERE amount_raw IS NOT NULL AND amount_number IS NULL ORDER BY row_no;

-- DQ-11 order_date NULL
SELECT row_no FROM orders WHERE order_date_raw IS NULL ORDER BY row_no;

-- DQ-12 order_date 형식 오류
SELECT row_no FROM orders WHERE order_date_raw IS NOT NULL AND order_date_parsed IS NULL ORDER BY row_no;

-- DQ-13 updated_at NULL
SELECT row_no FROM orders WHERE updated_at_raw IS NULL ORDER BY row_no;

-- DQ-14 updated_at 형식 오류
SELECT row_no FROM orders WHERE updated_at_raw IS NOT NULL AND updated_at_parsed IS NULL ORDER BY row_no;
