
-- Delivery Delay Analysis

SELECT

    COUNT(order_id) AS total_delivered_orders,

    ROUND(
        AVG(
            julianday(order_delivered_customer_date)
            - julianday(order_purchase_timestamp)
        ), 2
    ) AS avg_actual_delivery_days,

    ROUND(
        AVG(
            julianday(order_estimated_delivery_date)
            - julianday(order_purchase_timestamp)
        ), 2
    ) AS avg_estimated_delivery_days,

    ROUND(
        AVG(
            julianday(order_delivered_customer_date)
            - julianday(order_estimated_delivery_date)
        ), 2
    ) AS avg_delivery_delay_days,

    ROUND(
        MAX(
            julianday(order_delivered_customer_date)
            - julianday(order_estimated_delivery_date)
        ), 2
    ) AS maximum_delay_days,

    ROUND(
        MIN(
            julianday(order_delivered_customer_date)
            - julianday(order_estimated_delivery_date)
        ), 2
    ) AS minimum_delay_days

FROM olist_orders_dataset

WHERE order_status = 'delivered'
AND order_delivered_customer_date IS NOT NULL
AND order_estimated_delivery_date IS NOT NULL;
