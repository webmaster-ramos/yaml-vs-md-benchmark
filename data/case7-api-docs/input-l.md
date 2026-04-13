# API Documentation

## GET `/api/v2/products`

List all products with pagination

**Parameters:**

| Name | Type | Required | Default | Description |
|------|------|----------|---------|-------------|
| page | integer | No | 1 | Page number |
| per_page | integer | No | 20 | Items per page (max 100) |
| category | string | No | - | Filter by category slug |
| sort | string | No | created_at | Sort field: price, rating, created_at |

**Responses:**

- `200`: List of products
- `400`: Invalid parameters
- `401`: Unauthorized

---

## GET `/api/v2/products/{id}`

Get single product by ID

**Parameters:**

| Name | Type | Required | Default | Description |
|------|------|----------|---------|-------------|
| id | integer | Yes | - | Product ID |

**Responses:**

- `200`: Product object
- `404`: Product not found

---

## POST `/api/v2/orders`

Create a new order

**Parameters:**

| Name | Type | Required | Default | Description |
|------|------|----------|---------|-------------|
| items | array | Yes | - | Array of {product_id, quantity} |
| shipping_address | object | Yes | - | Address with street, city, country, postal_code |
| payment_method | string | Yes | - | Payment method: credit_card, paypal, bank_transfer |
| coupon_code | string | No | - | Optional coupon code |
| notes | string | No | - | Order notes |

**Responses:**

- `201`: Order created
- `400`: Validation error
- `422`: Unprocessable: out of stock or invalid coupon

---

## GET `/api/v2/orders/{id}`

Get order details

**Parameters:**

| Name | Type | Required | Default | Description |
|------|------|----------|---------|-------------|
| id | integer | Yes | - | Order ID |

**Responses:**

- `200`: Order with items and status
- `403`: Not your order
- `404`: Order not found

---

## PATCH `/api/v2/orders/{id}`

Update order (before shipping)

**Parameters:**

| Name | Type | Required | Default | Description |
|------|------|----------|---------|-------------|
| id | integer | Yes | - | Order ID |
| shipping_address | object | No | - | Updated address |
| notes | string | No | - | Updated notes |

**Responses:**

- `200`: Updated order
- `400`: Order already shipped
- `404`: Order not found

---

## DELETE `/api/v2/orders/{id}`

Cancel order (before shipping)

**Parameters:**

| Name | Type | Required | Default | Description |
|------|------|----------|---------|-------------|
| id | integer | Yes | - | Order ID |
| reason | string | Yes | - | Cancellation reason |

**Responses:**

- `200`: Order cancelled
- `400`: Cannot cancel shipped order
- `404`: Order not found

---

## GET `/api/v2/customers/me`

Get current customer profile

**Responses:**

- `200`: Customer profile
- `401`: Unauthorized

---

## PATCH `/api/v2/customers/me`

Update customer profile

**Parameters:**

| Name | Type | Required | Default | Description |
|------|------|----------|---------|-------------|
| name | string | No | - | Full name |
| email | string | No | - | Email address |
| phone | string | No | - | Phone number |
| language | string | No | - | Preferred language (en, es, de) |

**Responses:**

- `200`: Updated profile
- `400`: Validation error
- `409`: Email already exists

---

## POST `/api/v2/auth/login`

Authenticate and get access token

**Parameters:**

| Name | Type | Required | Default | Description |
|------|------|----------|---------|-------------|
| email | string | Yes | - | Account email |
| password | string | Yes | - | Account password |

**Responses:**

- `200`: Access token + refresh token
- `401`: Invalid credentials
- `429`: Too many attempts

---

## POST `/api/v2/auth/refresh`

Refresh access token

**Parameters:**

| Name | Type | Required | Default | Description |
|------|------|----------|---------|-------------|
| refresh_token | string | Yes | - | Valid refresh token |

**Responses:**

- `200`: New access token
- `401`: Invalid or expired refresh token

---

## GET `/api/v2/categories`

List all product categories

**Parameters:**

| Name | Type | Required | Default | Description |
|------|------|----------|---------|-------------|
| include_empty | boolean | No | False | Include categories with 0 products |

**Responses:**

- `200`: List of categories with product counts

---

## POST `/api/v2/reviews`

Submit a product review

**Parameters:**

| Name | Type | Required | Default | Description |
|------|------|----------|---------|-------------|
| product_id | integer | Yes | - | Product to review |
| rating | integer | Yes | - | Rating 1-5 |
| title | string | Yes | - | Review title |
| body | string | Yes | - | Review text |

**Responses:**

- `201`: Review created (pending moderation)
- `400`: Validation error
- `409`: Already reviewed this product

---

## GET `/api/v2/reviews`

List reviews for a product

**Parameters:**

| Name | Type | Required | Default | Description |
|------|------|----------|---------|-------------|
| product_id | integer | Yes | - | Product ID |
| sort | string | No | newest | Sort: newest, highest, lowest, helpful |
| page | integer | No | 1 | Page number |

**Responses:**

- `200`: List of approved reviews
- `404`: Product not found

---

## POST `/api/v2/cart/items`

Add item to cart

**Parameters:**

| Name | Type | Required | Default | Description |
|------|------|----------|---------|-------------|
| product_id | integer | Yes | - | Product ID |
| quantity | integer | No | 1 | Quantity to add |

**Responses:**

- `200`: Updated cart
- `400`: Out of stock
- `404`: Product not found

---

## GET `/api/v2/cart`

Get current cart contents

**Responses:**

- `200`: Cart with items, totals, and applicable discounts

---

## DELETE `/api/v2/cart/items/{product_id}`

Remove item from cart

**Parameters:**

| Name | Type | Required | Default | Description |
|------|------|----------|---------|-------------|
| product_id | integer | Yes | - | Product ID to remove |

**Responses:**

- `200`: Updated cart
- `404`: Item not in cart

---

## POST `/api/v2/subscriptions`

Create a recurring subscription

**Parameters:**

| Name | Type | Required | Default | Description |
|------|------|----------|---------|-------------|
| plan_id | string | Yes | - | Subscription plan ID |
| payment_method | string | Yes | - | Payment method token |
| billing_cycle | string | No | monthly | Billing cycle: monthly, quarterly, annual |

**Responses:**

- `201`: Subscription created
- `400`: Invalid plan or payment
- `402`: Payment failed

---

## GET `/api/v2/shipping/rates`

Calculate shipping rates

**Parameters:**

| Name | Type | Required | Default | Description |
|------|------|----------|---------|-------------|
| country | string | Yes | - | ISO 3166-1 alpha-2 country code |
| weight_kg | number | Yes | - | Total weight in kg |
| postal_code | string | No | - | Destination postal code |

**Responses:**

- `200`: Available shipping methods with rates
- `400`: Invalid country or weight

---

## POST `/api/v2/webhooks`

Register a webhook endpoint

**Parameters:**

| Name | Type | Required | Default | Description |
|------|------|----------|---------|-------------|
| url | string | Yes | - | HTTPS callback URL |
| events | array | Yes | - | Events to subscribe: order.created, order.shipped, payment.received |
| secret | string | No | - | Signing secret for payload verification |

**Responses:**

- `201`: Webhook registered
- `400`: Invalid URL or events
- `409`: URL already registered

---

## GET `/api/v2/analytics/sales`

Get sales analytics summary

**Parameters:**

| Name | Type | Required | Default | Description |
|------|------|----------|---------|-------------|
| period | string | Yes | - | Period: today, week, month, quarter, year |
| group_by | string | No | day | Group by: day, week, month |
| category | string | No | - | Filter by category slug |

**Responses:**

- `200`: Sales data with revenue, orders count, average order value
- `400`: Invalid period
- `403`: Admin access required

---

## POST `/api/v2/coupons`

Create a coupon code

**Parameters:**

| Name | Type | Required | Default | Description |
|------|------|----------|---------|-------------|
| code | string | Yes | - | Unique coupon code |
| discount_type | string | Yes | - | Type: percentage, fixed_amount, free_shipping |
| discount_value | number | Yes | - | Discount value (% or EUR amount) |
| min_order | number | No | 0 | Minimum order amount |
| max_uses | integer | No | - | Maximum total uses (null = unlimited) |
| expires_at | string | No | - | Expiration date (ISO 8601) |

**Responses:**

- `201`: Coupon created
- `400`: Validation error
- `409`: Coupon code already exists

---

## GET `/api/v2/inventory`

Get inventory levels

**Parameters:**

| Name | Type | Required | Default | Description |
|------|------|----------|---------|-------------|
| product_ids | array | No | - | Filter by product IDs (comma-separated) |
| low_stock | boolean | No | False | Only show items with stock < threshold |
| threshold | integer | No | 10 | Low stock threshold |

**Responses:**

- `200`: Inventory levels per product with warehouse breakdown
- `403`: Admin access required

---

## POST `/api/v2/exports`

Request data export

**Parameters:**

| Name | Type | Required | Default | Description |
|------|------|----------|---------|-------------|
| type | string | Yes | - | Export type: orders, customers, products, reviews |
| format | string | No | csv | Format: csv, json, xlsx |
| date_from | string | No | - | Start date filter (ISO 8601) |
| date_to | string | No | - | End date filter (ISO 8601) |

**Responses:**

- `202`: Export queued, download URL sent via email
- `400`: Invalid parameters
- `403`: Admin access required

---

## GET `/api/v2/search`

Full-text product search with filters

**Parameters:**

| Name | Type | Required | Default | Description |
|------|------|----------|---------|-------------|
| q | string | Yes | - | Search query |
| category | string | No | - | Category filter |
| price_min | number | No | - | Minimum price |
| price_max | number | No | - | Maximum price |
| in_stock | boolean | No | - | Only in-stock items |
| sort | string | No | relevance | Sort: relevance, price_asc, price_desc, rating |

**Responses:**

- `200`: Search results with facets and total count
- `400`: Query too short (min 2 chars)

---

## PUT `/api/v2/products/{id}/inventory`

Update product inventory

**Parameters:**

| Name | Type | Required | Default | Description |
|------|------|----------|---------|-------------|
| id | integer | Yes | - | Product ID |
| quantity | integer | Yes | - | New stock quantity |
| warehouse | string | No | default | Warehouse identifier |
| reason | string | No | - | Reason for adjustment |

**Responses:**

- `200`: Updated inventory
- `400`: Invalid quantity
- `404`: Product not found

---

## POST `/api/v2/notifications/send`

Send notification to customer

**Parameters:**

| Name | Type | Required | Default | Description |
|------|------|----------|---------|-------------|
| customer_id | integer | Yes | - | Target customer ID |
| channel | string | Yes | - | Channel: email, sms, push |
| template | string | Yes | - | Template name |
| variables | object | No | - | Template variables |

**Responses:**

- `200`: Notification sent
- `400`: Invalid template or channel
- `404`: Customer not found

---

## GET `/api/v2/returns`

List return requests

**Parameters:**

| Name | Type | Required | Default | Description |
|------|------|----------|---------|-------------|
| status | string | No | - | Filter: pending, approved, rejected, completed |
| page | integer | No | 1 | Page number |

**Responses:**

- `200`: List of return requests with items and status
- `403`: Admin access required

---

## POST `/api/v2/returns`

Create a return request

**Parameters:**

| Name | Type | Required | Default | Description |
|------|------|----------|---------|-------------|
| order_id | integer | Yes | - | Original order ID |
| items | array | Yes | - | Items to return: [{product_id, quantity, reason}] |
| preferred_refund | string | No | original_method | Refund method: original_method, store_credit |

**Responses:**

- `201`: Return request created
- `400`: Return window expired (30 days)
- `404`: Order not found

---
