import New_kingfishers_database 
import New_kingfishers_functions
def display_inventory():
    inventory = New_kingfishers_functions.get_inventory()
    print("\nAvailable Products:")
    print(f"{'Product ID':<12}{'Product Name':<20}{'Price':<10}{'Stock':<10}")
    print("-" * 50)
    for item in inventory:
        print(f"{item[0]:<12}{item[1]:<20}{item[2]:<10.2f}{item[3]:<10}")

def display_rawmaterials():
    rawmaterials = New_kingfishers_functions.get_RawMaterials()
    print("\nAvailable Products:")
    print(f"{'Raw material ID':<12}{'Raw material Name':<20}{'quantity':<10}{'minimum_quantity':<10}")
    print("-" * 50)
    for item in rawmaterials:
        print(f"{item[0]:<12}{item[1]:<20}{item[2]:<10.2f}{item[3]:<10}")

def add_new_customer():

    print("\nEnter Customer Details:")
    name = input("Name: ")
    address = input("Address: ")
    phone = input("Phone: ")

    try:
        customer_id= New_kingfishers_functions.add_customer(name, address, phone)
        print(f"Customer added successfully! Customer ID: {customer_id}")
    except Exception as e:
        print(f"Error: {e}")

def main():
    New_kingfishers_database.create_tables()

    while True:
        print("\nMenu:")
        print('0. add customer')
        print("1. View Inventory")
        print("2. Place Order")
        print("3. Manager Menu")
        print("4. order info")
        print("5. View all alerts at Warehouse")
        print("6. exit")
        choice = input("Enter your choice: ")

        if choice == '1':
            display_inventory()
        elif choice == '0':
            add_new_customer()


        elif choice == '2':
            try:
                customer_id = int(input("Enter Customer ID: "))
                employee_id = int(input("Enter Employee ID: "))
                product_id = int(input("Enter Product ID: "))
                quantity = int(input("Enter Quantity: "))

                order_id, total_price = New_kingfishers_functions.place_order(customer_id, employee_id, product_id, quantity)
                print(f"Order placed successfully! Order ID: {order_id}")
                print(f"Total Price: ${total_price:.2f}")

            except ValueError as e:
                print(f"Error: {e}")

        elif choice == '3':
            manager_menu()      
            
        elif choice == '4':
              search_and_display_orders()

        elif choice == '5':
            try:
                order_id, total_price = New_kingfishers_functions.place_order(customer_id, employee_id, product_id, quantity)
                print(f"Alert to warehouse: New order arrived. Order id is: {order_id}")
                print(f"Total price of the order is: {total_price}")
            except ValueError as e:
                print(f"Error placing order: {e}")
            except Exception as e:
                print("No alerts to Warehouse")

        elif choice == '6':
            print("____THANK YOU FOR SHOPPING WITH US!!____")
            break
        
        else:
            print("Invalid choice, try again.")


def set_threshold():
    raw_material_id = int(input("Enter Raw Material ID: "))
    minimum_quantity = int(input("Enter Minimum Threshold Quantity: "))
    New_kingfishers_functions.set_minimum_threshold(raw_material_id, minimum_quantity)
    print("Threshold set successfully.")

def view_low_stock_alerts():
    alerts = New_kingfishers_functions.check_raw_material_thresholds()
    if not alerts:
        print("All raw materials are above the minimum quantity.")
    else:
        print("Low Stock Alerts:")
        print(f"{'ID':<10}{'Name':<20}{'Quantity':<10}{'Minimum':<10}")
        for item in alerts:
            print(f"{item[0]:<10}{item[1]:<20}{item[2]:<10}{item[3]:<10}")

def place_restock():
    raw_material_id = int(input("Enter Raw Material ID: "))
    quantity = int(input("Enter Quantity to Restock: "))
    message = New_kingfishers_functions.place_restock_order(raw_material_id, quantity)
    print(message)

def manager_menu():
    while True:
        print("\nManager Menu:")
        print("1. View Raw materials Inventory")
        print("2. Set Minimum quantity")
        print("3. View Low Stock Alerts")
        print("4. Place Restock Order")
        print("5. Exit")
        choice = input("Enter your choice: ")

        if choice == '1':
            display_rawmaterials()
        elif choice == '2':
            set_threshold()
        elif choice == '3':
            view_low_stock_alerts()
        elif choice == '4':
            place_restock()
        elif choice == '5':
            break
        else:
            print("Invalid choice, try again.")
            

def search_and_display_orders():
    print("\nSearch Orders")
    search_by = input("Search by (1) Order ID or (2) Customer Name: ")
    
    if search_by == '1':
        order_id = input("Enter Order ID: ")
        orders = New_kingfishers_functions.get_order_details(order_id=order_id)
    elif search_by == '2':
        customer_name = input("Enter Customer Name: ")
        orders = New_kingfishers_functions.get_order_details(customer_name=customer_name)
    else:
        print("Invalid option. Returning to main menu.")
        return

    if isinstance(orders, str):
        print(orders)
    else:
        print("\nOrder Details:")
        for order in orders:
            print(f"Order ID: {order['Order ID']}")
            print(f"Customer Name: {order['Customer Name']}")
            print(f"Status: {order['Status']}")
            print(f"Employee Id: {order['Employee Id']}")
            print(f"Employee Name: {order['Employee Name']}")
            print(f"Orders: {order['Orders']}")
            print("-" * 40)



if __name__ == "__main__":
    main()
