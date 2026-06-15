from db import conn, cursor

# ----------------------------
# Register User
# ----------------------------
def register():

    username = input("Enter Username: ")
    password = input("Enter Password: ")
    role = input("Enter Role (Manager/Cashier): ")

    query = """
    INSERT INTO users(username,password,role)
    VALUES(%s,%s,%s)
    """

    cursor.execute(query, (username, password, role))
    conn.commit()

    print("User Registered Successfully")


# ----------------------------
# Login
# ----------------------------
def login():

    username = input("Username: ")
    password = input("Password: ")

    query = """
    SELECT role
    FROM users
    WHERE username=%s AND password=%s
    """

    cursor.execute(query, (username, password))

    result = cursor.fetchone()

    if result:
        print("Login Successful")
        print("Role:", result[0])
        return result[0]
    else:
        print("User does not exist or incorrect password")
        return None


# ----------------------------
# Add Product
# ----------------------------
def add_product():

    name = input("Product Name: ")
    price = float(input("Price: "))
    quantity = int(input("Quantity: "))

    query = """
    INSERT INTO products(name,price,quantity)
    VALUES(%s,%s,%s)
    """

    cursor.execute(query, (name, price, quantity))
    conn.commit()

    print("Product Added Successfully")


# ----------------------------
# Display Inventory
# ----------------------------
def display_products():

    cursor.execute("SELECT * FROM products")

    products = cursor.fetchall()

    print("\n===== INVENTORY =====")

    for product in products:
        print(product)


# ----------------------------
# Update Stock
# ----------------------------
def update_stock():

    product_id = int(input("Enter Product ID: "))
    quantity = int(input("Enter New Quantity: "))

    query = """
    UPDATE products
    SET quantity=%s
    WHERE id=%s
    """

    cursor.execute(query, (quantity, product_id))
    conn.commit()

    print("Stock Updated Successfully")


# ----------------------------
# Remove Product
# ----------------------------
def remove_product():

    product_id = int(input("Enter Product ID: "))

    query = """
    DELETE FROM products
    WHERE id=%s
    """

    cursor.execute(query, (product_id,))
    conn.commit()

    print("Product Removed Successfully")


# ----------------------------
# Generate Bill
# ----------------------------
def generate_bill():

    product_id = int(input("Enter Product ID: "))
    purchase_qty = int(input("Enter Quantity: "))

    query = """
    SELECT name,price,quantity
    FROM products
    WHERE id=%s
    """

    cursor.execute(query, (product_id,))
    product = cursor.fetchone() 

    if product is None:
        print("Product Not Found")
        return

    name, price, stock = product

    if purchase_qty > stock:
        print("Insufficient Stock")
        return

    total = price * purchase_qty

    print("\n===== BILL =====")
    print("Product :", name)
    print("Price   :", price)
    print("Quantity:", purchase_qty)
    print("Total   :", total)

    remaining_stock = stock - purchase_qty

    # Update stock
    cursor.execute(
        "UPDATE products SET quantity=%s WHERE id=%s",
        (remaining_stock, product_id)
   )

# Warning if stock is low
    if remaining_stock < 10:
        print(f"⚠ Warning: Only {remaining_stock} units of '{name}' are left in stock.")
        print("Please restock soon!")

# Save sale
    cursor.execute(
    """
    INSERT INTO sales(product_name, quantity, total_amount)
    VALUES(%s, %s, %s)
    """,
       (name, purchase_qty, total)
    )

    conn.commit()

    print("Bill Generated Successfully")
# ----------------------------
# Sales Report
# ----------------------------
def sales_report():

    cursor.execute("SELECT * FROM sales")

    sales = cursor.fetchall()

    print("\n===== SALES REPORT =====")

    for sale in sales:
        print(sale)


# ----------------------------
# Manager Menu
# ----------------------------
def manager_menu():

    while True:

        print("""
======== MANAGER MENU ========

1. Add Product
2. Display Inventory
3. Update Stock
4. Remove Product
5. Generate Bill
6. Sales Report
7. Logout

==============================
""")

        choice = input("Enter Choice: ")

        if choice == "1":
            add_product()

        elif choice == "2":
            display_products()

        elif choice == "3":
            update_stock()

        elif choice == "4":
            remove_product()

        elif choice == "5":
            generate_bill()

        elif choice == "6":
            sales_report()

        elif choice == "7":
            print("Logged Out Successfully")
            break

        else:
            print("Invalid Choice")


# ----------------------------
# Cashier Menu
# ----------------------------
def cashier_menu():

    while True:

        print("""
======== CASHIER MENU ========

1. Display Inventory
2. Generate Bill
3. Logout

==============================
""")

        choice = input("Enter Choice: ")

        if choice == "1":
            display_products()

        elif choice == "2":
            generate_bill()

        elif choice == "3":
            print("Logged Out Successfully")
            break

        else:
            print("Invalid Choice")


# ----------------------------
# Main Program
# ----------------------------
while True:

    print("""
========= BAKERY MANAGEMENT SYSTEM =========

1. Register
2. Login
3. Exit

============================================
""")

    choice = input("Enter Choice: ")

    if choice == "1":

        register()

    elif choice == "2":

        role = login()

        if role == "Manager":
            manager_menu()

        elif role == "Cashier":
            cashier_menu()

    elif choice == "3":

        print("Thank You")
        break

    else:
        print("Invalid Choice")