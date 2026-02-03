
# E-commerse Framwork - Endpoint Document

## 📦 Product API Endpoints

| Endpoint            | HTTP Method | Description                                                       | Authentication        |
|---------------------|------------|-------------------------------------------------------------------|-----------------------|
| `/api/products`     | GET        | Retrieve a paginated list of products; supports filtering/sorting | Public                |
| `/api/products/:id` | GET        | Retrieve detailed information about a specific product by ID      | Public                |
| `/api/products`     | POST       | Create a new product (admin only)                                 | Admin Authentication  |
| `/api/products/:id` | PUT        | Replace existing product data completely                          | Admin Authentication  |
| `/api/products/:id` | PATCH      | Update specific fields of a product                               | Admin Authentication  |
| `/api/products/:id` | DELETE     | Remove a product                                                   | Admin Authentication  |

## 👤 User API Endpoints

| Endpoint              | HTTP Method | Description                          | Authentication           |
|----------------------|------------|--------------------------------------|--------------------------|
| `/api/users/register`| POST       | Register a new user                  | Public                   |
| `/api/users/login`   | POST       | Authenticate user and return JWT     | Public                   |
| `/api/users/:id`     | GET        | Retrieve user profile                | Authenticated / Admin    |
| `/api/users/:id`     | PUT / PATCH| Update user profile                  | Authenticated / Admin    |
| `/api/users/:id`     | DELETE     | Delete user account                  | Admin or Self            |

## 🛒 Cart API Endpoints

| Endpoint               | HTTP Method | Description                              | Authentication     |
|------------------------|------------|------------------------------------------|--------------------|
| `/api/cart`            | GET        | Get current user's cart                  | Authenticated User |
| `/api/cart/items`      | POST       | Add an item to cart                      | Authenticated User |
| `/api/cart/items/:id`  | PATCH      | Update quantity or item details          | Authenticated User |
| `/api/cart/items/:id`  | DELETE     | Remove an item from cart                 | Authenticated User |
| `/api/cart/clear`      | POST       | Empty the entire cart                    | Authenticated User |

## 📦 Order API Endpoints

| Endpoint           | HTTP Method | Description                                      | Authentication            |
|--------------------|------------|--------------------------------------------------|---------------------------|
| `/api/orders`      | POST       | Create a new order (checkout)                    | Authenticated User        |
| `/api/orders`      | GET        | Retrieve orders (user-specific or all for admin) | Authenticated / Admin     |
| `/api/orders/:id`  | GET        | Retrieve detailed order information              | Authenticated / Admin     |
| `/api/orders/:id`  | PATCH      | Update order status (shipped, cancelled, etc.)   | Admin Only                |

## 🗂️ Category & Inventory API Endpoints

| Endpoint                     | HTTP Method | Description                     | Authentication          |
|------------------------------|------------|---------------------------------|-------------------------|
| `/api/categories`            | GET        | List all categories             | Public                  |
| `/api/categories/:id`        | GET        | Get category details            | Public                  |
| `/api/categories`            | POST       | Create a new category           | Admin                   |
| `/api/categories/:id`        | PUT / PATCH| Update category information     | Admin                   |
| `/api/categories/:id`        | DELETE     | Delete a category               | Admin                   |
| `/api/inventory/:product_id` | GET        | Check product inventory status  | Public / Authenticated  |
