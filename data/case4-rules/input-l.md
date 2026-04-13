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
| R26 | order.coupon_stacking == true AND order.coupons_count > 1 | reject: max 1 coupon per order | 0 |
| R27 | order.is_preorder == true | charge 50% now, 50% on shipping | 1 |
| R28 | order.total > 75 AND order.shipping_country IN ['ES', 'PT'] | free standard shipping Iberia | 3 |
| R29 | customer.failed_payments > 2 | require prepayment only | 0 |
| R30 | order.contains_fragile == true | add 6.99 EUR fragile handling | 2 |
| R31 | order.return_rate > 0.3 | flag for manual review | 0 |
| R32 | order.total > 500 AND order.payment_method == 'credit_card' | apply 3D Secure verification | 0 |
| R33 | order.items.any(item.stock < 5) | show low stock warning | 7 |
| R34 | order.scheduled_delivery IS NOT NULL | add 4.99 EUR scheduled delivery fee | 3 |
| R35 | customer.language == 'es' AND order.shipping_country == 'ES' | use Spanish invoice template | 8 |
| R36 | order.insurance_requested == true | add 2% of order total as insurance | 4 |
| R37 | order.total > 150 AND order.category == 'audio' | include free cable set | 6 |
| R38 | customer.is_wholesale == true | apply wholesale pricing tier | 1 |
| R39 | order.eco_packaging == true | waive packaging fee, add eco badge | 7 |
| R40 | order.shipping_country IN ['UK', 'CH', 'NO'] | add customs declaration, estimate duties | 2 |
| R41 | customer.cart_abandoned_count > 3 | offer 10% recovery discount via email | 9 |
| R42 | order.contains_digital_only == true | skip shipping, instant delivery | 1 |
| R43 | order.total > 50 AND order.is_first_order == true | apply 10% first order discount | 3 |
| R44 | order.delivery_address.is_PO_box == true | reject express shipping option | 2 |
| R45 | order.items_count > 20 | split into multiple shipments | 1 |
| R46 | customer.tier == 'gold' | priority processing, 1-day handling | 3 |
| R47 | order.includes_installation == true | add 49.99 EUR installation service | 4 |
| R48 | order.total > 300 AND order.payment_method == 'klarna' | offer 3-month installment plan | 5 |
| R49 | order.category == 'storage' AND order.items_count > 3 | apply storage bundle: 20% off | 4 |
| R50 | customer.subscribed_newsletter == false | show newsletter popup with 5% discount incentive | 10 |

## Orders to Process

| Order ID | VIP | Orders | Age(d) | Items | Total | Category | Country | Payment | Coupon |
|----------|-----|--------|--------|-------|-------|----------|---------|---------|--------|
| ORD-1001 | False | 2 | 317 | 5 | 640.46 | accessories | PT | credit_card | - |
| ORD-1002 | False | 20 | 79 | 12 | 317.8 | audio | PT | credit_card | - |
| ORD-1003 | True | 14 | 185 | 13 | 223.12 | peripherals | PT | bank_transfer | LAUNCH2026 |
| ORD-1004 | False | 17 | 263 | 7 | 91.6 | electronics | UK | credit_card | SAVE10 |
| ORD-1005 | False | 10 | 198 | 1 | 240.56 | furniture | PT | bank_transfer | SAVE10 |
| ORD-1006 | False | 12 | 87 | 3 | 222.45 | audio | PL | bank_transfer | - |
| ORD-1007 | False | 8 | 216 | 5 | 392.54 | electronics | UK | paypal | - |
| ORD-1008 | False | 15 | 305 | 10 | 164.48 | electronics | FR | paypal | - |
| ORD-1009 | True | 10 | 318 | 7 | 645.22 | audio | PL | paypal | LAUNCH2026 |
| ORD-1010 | True | 20 | 305 | 3 | 247.34 | storage | DE | klarna | - |
| ORD-1011 | False | 12 | 164 | 5 | 590.55 | accessories | PL | bank_transfer | - |
| ORD-1012 | False | 12 | 187 | 2 | 746.33 | peripherals | CH | bank_transfer | SAVE10 |
| ORD-1013 | False | 14 | 363 | 4 | 356.38 | audio | PT | klarna | LAUNCH2026 |
| ORD-1014 | False | 9 | 124 | 5 | 530.34 | accessories | US | klarna | - |
| ORD-1015 | False | 19 | 246 | 10 | 326.64 | storage | US | credit_card | - |
| ORD-1016 | False | 17 | 305 | 11 | 732.38 | electronics | DE | paypal | - |
| ORD-1017 | False | 1 | 289 | 11 | 545.2 | furniture | UK | klarna | - |
| ORD-1018 | False | 8 | 114 | 9 | 600.01 | storage | CH | bank_transfer | LAUNCH2026 |
| ORD-1019 | False | 14 | 348 | 10 | 555.45 | peripherals | UK | credit_card | LAUNCH2026 |
| ORD-1020 | False | 13 | 44 | 2 | 666.74 | accessories | FR | paypal | - |
