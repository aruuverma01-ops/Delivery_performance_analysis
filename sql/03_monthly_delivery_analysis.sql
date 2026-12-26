
SELECT
    STRFTIME(
        '%Y-%m',
        order_delivered_customer_date
    ) AS delivery_month,

    COUNT(*) AS total_delivered_orders,

    SUM(
        CASE
            WHEN order_delivered_customer_date
                 <= order_estimated_delivery_date
            THEN 1 ELSE 0
        END
    ) AS on_time_orders,

    SUM(
        CASE
            WHEN order_delivered_customer_date
                 > order_estimated_delivery_date
            THEN 1 ELSE 0
        END
    ) AS late_orders,

    ROUND(
        100.0 * SUM(
            CASE
                WHEN order_delivered_customer_date
                     <= order_estimated_delivery_date
                THEN 1 ELSE 0
            END
        ) / COUNT(*), 2
    ) AS on_time_delivery_percentage

FROM olist_orders_dataset

WHERE order_status = 'delivered'
AND order_delivered_customer_date IS NOT NULL

GROUP BY delivery_month

ORDER BY delivery_month;
