import sqlite3

def create_tables():
    conn = sqlite3.connect('new_kingfishers.db')
    cursor = conn.cursor()

    # Create tables
    cursor.executescript('''
    CREATE TABLE IF NOT EXISTS Customer (
        customer_id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        address TEXT,
        phone TEXT
    );
    CREATE TABLE IF NOT EXISTS Employee (
        employee_id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        role TEXT NOT NULL
    );
    CREATE TABLE IF NOT EXISTS CustomerOrder (
        order_id INTEGER PRIMARY KEY,
        customer_id INTEGER,
        employee_id INTEGER,
        status TEXT CHECK(status IN ('Open', 'Closed','In Process','At Warehouse')),
        Orders Text,
        FOREIGN KEY (customer_id) REFERENCES Customer(customer_id),
        FOREIGN KEY (employee_id) REFERENCES Employee(employee_id)
    );
    CREATE TABLE IF NOT EXISTS Product (
        product_id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        price REAL NOT NULL,
        quantity INTEGER DEFAULT 0
    );
    CREATE TABLE IF NOT EXISTS Inventory (
        inventory_id INTEGER PRIMARY KEY,
        product_id INTEGER,
        quantity INTEGER DEFAULT 0,
        FOREIGN KEY (product_id) REFERENCES Product(product_id)
    );
    CREATE TABLE IF NOT EXISTS RawMaterial (
        rawMaterial_id INTEGER PRIMARY KEY,
        name TEXT,
        quantity INTEGER DEFAULT 0,
        minimum_quantity INTEGER DEFAULT 0
    );
    CREATE TABLE IF NOT EXISTS ProductRawMaterial (
        product_id INTEGER,
        rawMaterial_id INTEGER,
        quantity_required INTEGER,
        PRIMARY KEY (product_id, rawMaterial_id),
        FOREIGN KEY (product_id) REFERENCES Product(product_id),
        FOREIGN KEY (rawMaterial_id) REFERENCES RawMaterial(rawMaterial_id)
    );
    ''')

    conn.commit()
    print("Database setup complete.")

# Function to populate tables

    # Insert sample data into Customer table
    customers = [
        ('Shah Rukh Khan', 'Mannat, Mumbai', '555-0001'),
        ('Amitabh Bachchan', 'Jalsa, Mumbai', '555-0002'),
        ('Rajinikanth', 'Poes Garden, Chennai', '555-0003'),
        ('Salman Khan', 'Galaxy Apartments, Mumbai', '555-0004'),
        ('Aamir Khan', 'Freeda Apartments, Mumbai', '555-0005'),
        ('Ranveer Singh', 'Khar, Mumbai', '555-0006'),
        ('Akshay Kumar', 'Juhu, Mumbai', '555-0007'),
        ('Ajay Devgn', 'Juhu, Mumbai', '555-0008'),
        ('Hrithik Roshan', 'Juhu, Mumbai', '555-0009'),
        ('Mohanlal', 'Kochi, Kerala', '555-0010'),
        ('Kamal Haasan', 'Alwarpet, Chennai', '555-0011'),
        ('Mahesh Babu', 'Jubilee Hills, Hyderabad', '555-0012'),
        ('Ram Charan', 'Jubilee Hills, Hyderabad', '555-0013'),
        ('Prabhas', 'Film Nagar, Hyderabad', '555-0014'),
        ('Nagarjuna', 'Banjara Hills, Hyderabad', '555-0015')
    ]
    cursor.executemany("INSERT INTO Customer (name, address, phone) VALUES (?, ?, ?)", customers)
    print("Sample data added to Customer table.")

    # Insert sample data into Employee table
    employees = [
        ('Walter White', 'Sales Manager'),
        ('Jesse Pinkman', 'Warehouse Staff'),
        ('Gustavo Fring', 'Production Manager'),
        ('Saul Goodman', 'Customer Service Rep'),
        ('Hank Schrader', 'Administrator'),
        ('Skyler White', 'Finance Manager'),
        ('Mike Ehrmantraut', 'Warehouse Staff'),
        ('Marie Schrader', 'Customer Service Rep'),
        ('Jane Margolis', 'Customer Service Rep'),
        ('Hector Salamanca', 'Warehouse Staff'),
        ('Ted Beneke', 'Finance Manager'),
        ('Victor', 'Warehouse Staff'),
        ('Tyrus Kitt', 'Administrator'),
        ('Tuco Salamanca', 'Customer Service Rep'),
        ('Lydia Rodarte-Quayle', 'Production Manager')
    ]
    cursor.executemany("INSERT INTO Employee (name, role) VALUES (?, ?)", employees)
    print("Sample data added to Employee table.")

    # Insert sample data into CustomerOrder table
    orders = [
        (1, 2, 'Open',"coffee table - 5"), (2, 5, 'At Warehouse','sofa set - 7'), (3, 15, 'In Process','Bookshelf - 2'), (4, 6, 'Closed','Shor rack - 1,,Bookshelf - 2'), (5, 9, 'In Process','Bedframe - 5'),
        (6, 1, 'Closed','Desk - 5'), (7, 1, 'In Process','Coffee table - 2,Dining table - 1'), (8, 5, 'Closed','Office Chair - 2'), (9, 6, 'Open','TV stand - 4'), (10, 10, 'Closed','Cabinet - 1'),
        (11, 12, 'Open','Bookshelf - 3'), (12, 14, 'Closed','Wardrobe - 1'), (13, 11, 'In Process','Sofa set - 1 , Bookshelf - 1'), (14, 8, 'At Warehouse','Dining table - 1 , Sofaset - 2'), (15, 1, 'At Warehouse','ArmChair - 2')
    ]
    cursor.executemany("INSERT INTO CustomerOrder (customer_id, employee_id, status,Orders) VALUES (?, ?, ?,?)", orders)
    print("Sample data added to CustomerOrder table.")

    # Insert sample data into products table
    products = [
        (1, 'Dining Table', 250.0, 15),
        (2, 'Sofa Set', 600.0, 10),
        (3, 'Coffee Table', 120.0, 25),
        (4, 'Armchair', 150.0, 20),
        (5, 'Bookshelf', 200.0, 12),
        (6, 'Wardrobe', 800.0, 8),
        (7, 'Bed Frame', 500.0, 30),
        (8, 'Nightstand', 80.0, 40),
        (9, 'Desk', 300.0, 18),
        (10, 'Office Chair', 120.0, 22),
        (11, 'Cabinet', 400.0, 16),
        (12, 'TV Stand', 150.0, 15),
        (13, 'Recliner', 250.0, 12),
        (14, 'Side Table', 90.0, 28),
        (15, 'Shoe Rack', 60.0, 20)
        ]
    cursor.executemany("INSERT INTO Product (product_id, name, price, quantity) VALUES (?, ?, ?, ?)", products)
    print("Sample data added to Product table.")

    # Insert sample data into Inventory table
    inventory = [
        (1, 1, 15), (2, 2, 10), (3, 3, 25), (4, 4, 20), (5, 5, 12),
        (6, 6, 8), (7, 7, 30), (8, 8, 40), (9, 9, 18), (10, 10, 22),
        (11, 11, 16), (12, 12, 15), (13, 13, 12), (14, 14, 28), (15, 15, 20)
    ]
    cursor.executemany("INSERT INTO Inventory (inventory_id, product_id, quantity) VALUES (?, ?, ?)", inventory)
    print("Sample data added to Inventory table.")

    # Insert sample data into RawMaterial table
    raw_materials = [
        ('Wood', 500, 100), ('Metal', 300, 60), ('Glass', 200, 30), ('Fabric', 400, 90), ('Leather', 150, 25),
        ('Foam', 250, 70), ('Plastic', 300, 80), ('Plywood', 350, 85), ('Nails', 1000, 250), ('Paint', 180, 50),
        ('Stain', 200, 45), ('Varnish', 120, 30), ('Adhesive', 250, 50), ('Hinges', 500, 100), ('Screws', 1200, 400)
    ]
    cursor.executemany("INSERT INTO RawMaterial (name, quantity, minimum_quantity) VALUES (?, ?, ?)", raw_materials)
    print("Sample data added to RawMaterial table.")

    # Insert sample data into ProductRawMaterial table
    product_raw_materials = [
        (1, 315, 10), (2, 316, 5), (3, 317, 3), (4, 318, 8), (5, 319, 4),
        (6, 320, 6), (7, 321, 7), (8, 322, 5), (9, 323, 2), (10, 324, 9),
        (11, 325, 4), (12, 326, 3), (13, 327, 6), (14, 328, 8), (15, 329, 10)
    ]
    cursor.executemany("INSERT INTO ProductRawMaterial (product_id, rawMaterial_id, quantity_required) VALUES (?, ?, ?)", product_raw_materials)
    print("Sample data added to ProductRawMaterial table.")

    conn.commit()
    #conn.close()
    print("Database populated with sample data.")

if __name__ == "__main__":
    create_tables()
