# Business Rules

## Rules

| ID | Condition | Action | Priority |
|----|-----------|--------|----------|
| R1 | order.total > 100 | apply 10% discount | 1 |
| R2 | order.category == 'electronics' AND order.total > 500 | free shipping | 2 |
| R3 | customer.is_vip == true | apply additional 5% discount | 3 |
| R4 | order.shipping_country NOT IN ['ES', 'PT', 'FR', 'DE', 'IT'] | add 15 EUR surcharge | 1 |
| R5 | coupon_code == 'LAUNCH2026' | free shipping AND 20% discount (max 50 EUR) | 0 |
| R6 | order.items_count > 5 | apply 5% bulk discount | 4 |
| R7 | order.payment_method == 'bank_transfer' | apply 2% payment discount | 5 |
| R8 | order.total < 25 | add 4.99 EUR handling fee | 1 |

## Orders to Process

| Order ID | VIP | Orders | Age(d) | Items | Total | Category | Country | Payment | Coupon |
|----------|-----|--------|--------|-------|-------|----------|---------|---------|--------|
| ORD-1001 | True | 1 | 269 | 1 | 672.86 | electronics | NO | credit_card | - |
| ORD-1002 | False | 20 | 119 | 2 | 568.66 | electronics | DE | klarna | - |
| ORD-1003 | False | 20 | 342 | 15 | 497.05 | furniture | NO | klarna | - |
| ORD-1004 | False | 17 | 211 | 1 | 23.21 | accessories | IT | paypal | - |
| ORD-1005 | False | 13 | 92 | 2 | 735.26 | storage | FR | bank_transfer | - |
