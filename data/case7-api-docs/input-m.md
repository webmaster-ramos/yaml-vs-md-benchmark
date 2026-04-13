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
