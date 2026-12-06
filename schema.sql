-- Run once in a fresh t9c_lab database as its local administrator.
BEGIN;
CREATE TABLE public.orders (
    order_id integer PRIMARY KEY,
    status text NOT NULL,
    payment_total numeric(10, 2) NOT NULL
);
INSERT INTO public.orders VALUES (101, 'shipped', 49.90), (102, 'pending', 24.50);
CREATE ROLE t9c_support LOGIN;
CREATE ROLE t9c_finance LOGIN;
GRANT SELECT (order_id, status) ON public.orders TO t9c_support;
GRANT SELECT (order_id, status, payment_total) ON public.orders TO t9c_finance;
COMMIT;
