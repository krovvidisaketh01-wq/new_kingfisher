# New Kingfishers – Furniture Inventory & Order Management System

A command-line application for managing customers, orders, product inventory, and raw materials for a furniture business. Built with Python and SQLite.

---

## Table of Contents

1. [Overview](#overview)
2. [Project Structure](#project-structure)
3. [Database Schema](#database-schema)
4. [Features](#features)
5. [Getting Started](#getting-started)
6. [Usage Guide](#usage-guide)
7. [Sample Data](#sample-data)
8. [Dependencies](#dependencies)

---

## Overview

New Kingfishers is a lightweight inventory and order management system designed for a furniture manufacturing and retail business. It allows staff to track products, manage customer orders, monitor raw material stock levels, and receive low-stock alerts — all through a simple terminal-based menu interface.

---

## Project Structure

```
├── new_kingfishers.db            # SQLite database file
├── New_kingfishers_database.py   # Database setup and sample data population
├── New_kingfishers_functions.py  # Core business logic and database queries
├── New_kingfishers_UI.py         # Command-line user interface
└── README.md                     # This file
```

| File | Purpose |
|------|---------|
| `New_kingfishers_database.py` | Creates all database tables and inserts sample/seed data. |
| `New_kingfishers_functions.py` | Contains reusable functions for inventory lookup, order placement, raw material management, and order search. |
| `New_kingfishers_UI.py` | Provides the interactive menu system that ties everything together for end users. |
| `new_kingfishers.db` | Pre-populated SQLite database file. |

---

## Database Schema

The system uses seven interconnected tables:

```
Customer ──────────┐
                    ├──> CustomerOrder
Employee ──────────┘

Product ───────────┬──> Inventory
                   │
                   └──> ProductRawMaterial <──── RawMaterial
```

### Tables

**Customer** — Stores customer contact information.
- `customer_id` (PK), `name`, `address`, `phone`

**Employee** — Stores employee details and roles.
- `employee_id` (PK), `name`, `role`

**CustomerOrder** — Tracks orders placed by customers and handled by employees.
- `order_id` (PK), `customer_id` (FK), `employee_id` (FK), `status`, `Orders`
- Status values: `Open`, `Closed`, `In Process`, `At Warehouse`

**Product** — Catalogue of furniture products with pricing.
- `product_id` (PK), `name`, `price`, `quantity`

**Inventory** — Tracks current stock levels for each product.
- `inventory_id` (PK), `product_id` (FK), `quantity`

**RawMaterial** — Tracks raw materials with minimum threshold quantities.
- `rawMaterial_id` (PK), `name`, `quantity`, `minimum_quantity`

**ProductRawMaterial** — Maps which raw materials are needed for each product.
- `product_id` (FK), `rawMaterial_id` (FK), `quantity_required`

---

## Features

### Customer Management
- Add new customers with name, address, and phone number.

### Order Management
- Place new orders by specifying customer, employee, product, and quantity.
- Automatic stock deduction from inventory upon order placement.
- Order total is calculated automatically based on product price and quantity.
- Search orders by Order ID or Customer Name.

### Inventory Tracking
- View all products with current stock levels and pricing.
- Stock is updated in real time as orders are placed.

### Raw Material Management (Manager Menu)
- View all raw materials and their current quantities.
- Set minimum threshold quantities for any raw material.
- View low-stock alerts for materials below their threshold.
- Place restock orders to replenish raw material quantities.

### Warehouse Alerts
- View alerts for orders that have arrived at the warehouse.

---

## Getting Started

### Prerequisites
- Python 3.6 or higher
- No external packages required — uses only the Python standard library (`sqlite3`)

### Installation

1. Clone or download the project files into a single directory.
2. Ensure all four files are in the same folder:
   - `new_kingfishers.db`
   - `New_kingfishers_database.py`
   - `New_kingfishers_functions.py`
   - `New_kingfishers_UI.py`

### Running the Application

```bash
python New_kingfishers_UI.py
```

On first run, the database tables are created automatically (if they don't already exist). If using the provided `new_kingfishers.db`, the sample data is already loaded.

---

## Usage Guide

### Main Menu

```
0. Add Customer        – Register a new customer
1. View Inventory      – Display all products with prices and stock
2. Place Order         – Create a new order for a customer
3. Manager Menu        – Access raw material management tools
4. Order Info          – Search orders by ID or customer name
5. View Warehouse Alerts – Check for new orders at the warehouse
6. Exit                – Close the application
```

### Manager Menu

Accessible from the main menu (option 3):

```
1. View Raw Materials Inventory   – List all raw materials and quantities
2. Set Minimum Quantity           – Configure low-stock threshold for a material
3. View Low Stock Alerts          – See materials below their minimum quantity
4. Place Restock Order            – Add stock to a raw material
5. Exit                           – Return to main menu
```

### Example Workflow: Placing an Order

1. Start the application and select option `2` (Place Order).
2. Enter the Customer ID, Employee ID, Product ID, and desired quantity.
3. The system checks stock availability, deducts inventory, and returns the Order ID and total price.

---

## Sample Data

The database comes pre-loaded with:

- **15 Customers** — Named after popular Indian film actors.
- **15 Employees** — Named after characters from *Breaking Bad*, with roles including Sales Manager, Warehouse Staff, Production Manager, Customer Service Rep, Finance Manager, and Administrator.
- **15 Orders** — In various statuses (Open, Closed, In Process, At Warehouse).
- **15 Products** — Furniture items such as Dining Table, Sofa Set, Coffee Table, Bookshelf, Wardrobe, Bed Frame, Desk, Office Chair, and more.
- **15 Inventory Records** — One per product with initial stock quantities.
- **15 Raw Materials** — Including Wood, Metal, Glass, Fabric, Leather, Foam, Nails, Paint, Screws, and others.
- **15 Product–Raw Material Mappings** — Linking products to the materials required to make them.

---

## Dependencies

| Dependency | Version | Notes |
|------------|---------|-------|
| Python     | 3.6+    | Required |
| sqlite3    | Built-in | Included with Python standard library |

No third-party packages are required.
