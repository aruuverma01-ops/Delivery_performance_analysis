
-- City-wise Delivery Performance Analysis

SELECT
    c.customer_city,

    COUNT(*) AS total_delivered_orders,

    SUM(
        CASE
            WHEN o.order_delivered_customer_date
                 <= o.order_estimated_delivery_date
            THEN 1 ELSE 0
        END
    ) AS on_time_orders,

    SUM(
        CASE
            WHEN o.order_delivered_customer_date
                 > o.order_estimated_delivery_date
            THEN 1 ELSE 0
        END
    ) AS late_orders,

    ROUND(
        100.0 * SUM(
            CASE
                WHEN o.order_delivered_customer_date
                     <= o.order_estimated_delivery_date
                THEN 1 ELSE 0
            END
        ) / COUNT(*), 2
    ) AS on_time_delivery_percentage

FROM olist_orders_dataset o

JOIN olist_customers_dataset c
    ON o.customer_id = c.customer_id

WHERE o.order_status = 'delivered'
AND o.order_delivered_customer_date IS NOT NULL

GROUP BY c.customer_city

ORDER BY late_orders DESC

LIMIT 20;
