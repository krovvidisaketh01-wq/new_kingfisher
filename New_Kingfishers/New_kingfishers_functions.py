import sqlite3

def get_inventory():
    conn = sqlite3.connect('new_kingfishers.db')
    cursor = conn.cursor()
    cursor.execute('''
        SELECT p.product_id, p.name, p.price, i.quantity
        FROM Product p
        JOIN Inventory i ON p.product_id = i.product_id
    ''')
    inventory = cursor.fetchall()
    conn.close()
    return inventory

def get_RawMaterials():
    conn = sqlite3.connect('new_kingfishers.db')
    cursor = conn.cursor()
    cursor.execute('''
        SELECT rawMaterial_id, name, quantity, minimum_quantity
        FROM RawMaterial
    ''')
    raw_materials = cursor.fetchall()
    conn.close()
    return raw_materials



def add_customer(name, address, phone):
    conn = sqlite3.connect('new_kingfishers.db')
    cursor = conn.cursor()

    # Insert the new customer into the Customer table
    cursor.execute('INSERT INTO Customer (name, address, phone) VALUES (?, ?, ?)', (name, address, phone))

    conn.commit()
    
    # Retrieve the customer ID of the newly added customer
    customer_id = cursor.lastrowid
    return customer_id


def place_order(customer_id, employee_id, product_id, quantity):
    conn = sqlite3.connect('new_kingfishers.db')
    cursor = conn.cursor()

    cursor.execute('SELECT quantity FROM Inventory WHERE product_id = ?', (product_id,))
    stock = cursor.fetchone()
    if not stock or stock[0] < quantity:
        conn.close()
        raise ValueError("Insufficient stock.")

    # Deduct stock
    cursor.execute('UPDATE Inventory SET quantity = quantity - ? WHERE product_id = ?', (quantity, product_id))

    # Create new order
    cursor.execute('SELECT name FROM Product WHERE product_id = ?', (product_id,))
    product_name = cursor.fetchone()[0]

    # Create order description
    order_description = f"{product_name} - {quantity}"

    # Insert into CustomerOrder
    cursor.execute(
        '''
        INSERT INTO CustomerOrder (customer_id, employee_id, status, Orders)
        VALUES (?, ?, 'Open', ?)
        ''',
        (customer_id, employee_id, order_description)
    )
    order_id = cursor.lastrowid

    # Get total price of the order
    cursor.execute('SELECT price FROM Product WHERE product_id = ?', (product_id,))
    price = cursor.fetchone()[0]
    total_price = price * quantity

    conn.commit()
    conn.close()
    return order_id, total_price

def set_minimum_threshold(raw_material_id, minimum_quantity):
    conn = sqlite3.connect('new_kingfishers.db')
    cursor = conn.cursor()
    cursor.execute('UPDATE RawMaterial SET minimum_quantity = ? WHERE rawMaterial_id = ?', (minimum_quantity, raw_material_id))
    conn.commit()
    conn.close()

def check_raw_material_thresholds():
    conn = sqlite3.connect('new_kingfishers.db')
    cursor = conn.cursor()
    cursor.execute('SELECT rawMaterial_id, name, quantity, minimum_quantity FROM RawMaterial WHERE quantity < minimum_quantity')
    low_stock_items = cursor.fetchall()
    conn.close()
    return low_stock_items

def place_restock_order(raw_material_id, quantity):
    conn = sqlite3.connect('new_kingfishers.db')
    cursor = conn.cursor()
    cursor.execute('UPDATE RawMaterial SET quantity = quantity + ? WHERE rawMaterial_id = ?', (quantity, raw_material_id))
    conn.commit()
    conn.close()
    return f"Order placed for {quantity} units of raw material ID {raw_material_id}."



def get_order_details(order_id=None, customer_name=None):
    conn = sqlite3.connect('new_kingfishers.db')
    cursor = conn.cursor()

    if order_id:
        cursor.execute('''
            SELECT o.order_id, c.name AS customer_name, o.status, o.employee_id, e.name AS employee_name, o.Orders
            FROM CustomerOrder o
            JOIN Customer c ON o.customer_id = c.customer_id
            JOIN Employee e ON o.employee_id = e.employee_id
            WHERE o.order_id = ?
        ''', (order_id,))
    elif customer_name:
        cursor.execute('''
            SELECT o.order_id, c.name AS customer_name, o.status, o.employee_id, e.name AS employee_name, o.Orders
            FROM CustomerOrder o
            JOIN Customer c ON o.customer_id = c.customer_id
            JOIN Employee e ON o.employee_id = e.employee_id
            WHERE c.name LIKE ?
        ''', (f"%{customer_name}%",))
    else:
        conn.close()
        return "No search parameters provided."

    orders = cursor.fetchall()
    conn.close()

    if not orders:
        return "No orders found."

    # Format the orders for easier display
    formatted_orders = []
    for order in orders:
        formatted_orders.append({
            "Order ID": order[0],
            "Customer Name": order[1],
            "Status": order[2],
            "Employee Id": order[3],
            "Employee Name": order[4],
            "Orders":order[5]
        })
    return formatted_orders

