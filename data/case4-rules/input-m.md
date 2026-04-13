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
| R9 | customer.orders_count > 10 | loyalty bonus: free gift wrap | 6 |
| R10 | order.contains_hazardous == true | add 25 EUR hazmat shipping | 0 |
| R11 | order.weight_kg > 30 | add 12 EUR heavy item surcharge | 2 |
| R12 | order.is_gift == true | add gift wrapping 3.99 EUR | 7 |
| R13 | order.delivery_speed == 'express' | add 9.99 EUR express fee | 1 |
| R14 | customer.account_age_days < 30 | require payment verification | 0 |
| R15 | order.total > 1000 | apply 15% discount, assign account manager | 1 |
| R16 | order.currency != 'EUR' | add 2.5% currency conversion fee | 2 |
| R17 | order.shipping_country == 'ES' AND order.total > 50 | free shipping within Spain | 3 |
| R18 | order.has_subscription == true | apply 10% subscription discount | 2 |
| R19 | order.time_of_day BETWEEN '22:00' AND '06:00' | apply 5% night owl discount | 8 |
| R20 | customer.referred_by IS NOT NULL | apply 10 EUR referral credit | 4 |
| R21 | order.items_count == 1 AND order.total < 15 | suggest bundle: add related item for 20% off | 9 |
| R22 | order.shipping_method == 'pickup' | waive shipping, apply 3% pickup discount | 3 |
| R23 | customer.birthday_month == current_month | apply 15% birthday discount (max 30 EUR) | 5 |
| R24 | order.category == 'furniture' AND order.shipping_country != 'ES' | add 45 EUR international furniture shipping | 1 |
| R25 | order.total > 200 AND customer.is_vip == false | offer VIP upgrade | 10 |

## Orders to Process

| Order ID | VIP | Orders | Age(d) | Items | Total | Category | Country | Payment | Coupon |
|----------|-----|--------|--------|-------|-------|----------|---------|---------|--------|
| ORD-1001 | False | 8 | 182 | 5 | 638.0 | electronics | UK | klarna | LAUNCH2026 |
| ORD-1002 | False | 7 | 154 | 11 | 664.17 | electronics | NO | credit_card | - |
| ORD-1003 | False | 12 | 283 | 8 | 54.33 | electronics | FR | credit_card | LAUNCH2026 |
| ORD-1004 | True | 20 | 170 | 10 | 782.09 | electronics | NL | credit_card | - |
| ORD-1005 | False | 18 | 244 | 5 | 46.78 | electronics | NO | paypal | SAVE10 |
| ORD-1006 | False | 1 | 92 | 15 | 681.84 | electronics | DE | bank_transfer | LAUNCH2026 |
| ORD-1007 | True | 9 | 84 | 10 | 199.97 | furniture | NO | paypal | LAUNCH2026 |
| ORD-1008 | False | 4 | 353 | 12 | 71.96 | accessories | UK | credit_card | - |
| ORD-1009 | False | 2 | 175 | 10 | 617.51 | storage | US | paypal | - |
| ORD-1010 | False | 14 | 252 | 4 | 291.09 | furniture | US | bank_transfer | SAVE10 |
