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
