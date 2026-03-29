INSERT INTO users (id, full_name, email, password_hash, currency)
VALUES ('2d5f58f7-3d08-4e63-bce7-4d87d64c419f', 'Alex Carter', 'alex@example.com', '$2b$12$fQGv2a7w0D1m6lpMy3A9Iub6z9s91I0RkNvztNFVQVw1Gc7YCOjxO', 'USD')
ON CONFLICT (email) DO NOTHING;

INSERT INTO categories (id, user_id, name, color, icon, is_system) VALUES
('0fd2f7df-918e-474f-b1cf-b084fb5067db', NULL, 'Food', '#d97706', 'utensils', TRUE),
('11d62767-fcab-41ea-8dcf-321be08fc8b5', NULL, 'Travel', '#2563eb', 'plane', TRUE),
('4b3cf484-fec2-4c61-b1c6-9eb279b109da', NULL, 'Shopping', '#9333ea', 'bag', TRUE),
('9db6207e-c276-450e-82e8-c21dfd981d5d', NULL, 'Bills', '#dc2626', 'receipt', TRUE),
('b43f5a52-e714-47c4-a86a-8fc08f2db9a9', NULL, 'Entertainment', '#0891b2', 'film', TRUE)
ON CONFLICT DO NOTHING;

INSERT INTO expenses (user_id, category_id, merchant, note, amount, expense_date, payment_method, source, tags, is_recurring) VALUES
('2d5f58f7-3d08-4e63-bce7-4d87d64c419f', '0fd2f7df-918e-474f-b1cf-b084fb5067db', 'Blue Tokai', 'Coffee with client', 14.50, CURRENT_DATE - INTERVAL '1 day', 'card', 'manual', '["coffee","client"]', FALSE),
('2d5f58f7-3d08-4e63-bce7-4d87d64c419f', '11d62767-fcab-41ea-8dcf-321be08fc8b5', 'Uber', 'Airport ride', 32.00, CURRENT_DATE - INTERVAL '3 day', 'card', 'manual', '["airport"]', FALSE),
('2d5f58f7-3d08-4e63-bce7-4d87d64c419f', '9db6207e-c276-450e-82e8-c21dfd981d5d', 'Airtel Fiber', 'Home internet', 58.00, CURRENT_DATE - INTERVAL '7 day', 'upi', 'manual', '["internet"]', TRUE),
('2d5f58f7-3d08-4e63-bce7-4d87d64c419f', '4b3cf484-fec2-4c61-b1c6-9eb279b109da', 'Amazon', 'Desk accessories', 74.99, CURRENT_DATE - INTERVAL '10 day', 'card', 'manual', '["workspace"]', FALSE),
('2d5f58f7-3d08-4e63-bce7-4d87d64c419f', 'b43f5a52-e714-47c4-a86a-8fc08f2db9a9', 'Netflix', 'Monthly plan', 12.99, CURRENT_DATE - INTERVAL '15 day', 'card', 'manual', '["subscription"]', TRUE);

INSERT INTO budgets (user_id, category_id, name, amount_limit, period, alert_threshold) VALUES
('2d5f58f7-3d08-4e63-bce7-4d87d64c419f', '0fd2f7df-918e-474f-b1cf-b084fb5067db', 'Food Budget', 300.00, 'monthly', 80),
('2d5f58f7-3d08-4e63-bce7-4d87d64c419f', '9db6207e-c276-450e-82e8-c21dfd981d5d', 'Bills Budget', 220.00, 'monthly', 90),
('2d5f58f7-3d08-4e63-bce7-4d87d64c419f', NULL, 'Overall Monthly Budget', 1800.00, 'monthly', 85);
