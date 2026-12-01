
import csv
import json
import os

# =====================================
# 1. LOAD INVENTORY
# =====================================

def load_inventory():

    products = []

    with open("products.csv", "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            product = {
                "product_id": row["product_id"],
                "product_name": row["product_name"],
                "price": float(row["price"]),
                "stock": int(row["stock"])
            }

            products.append(product)

    return products


# =====================================
# 2. DISPLAY PRODUCTS
# =====================================

def display_products():

    print("\n========== PRODUCT INVENTORY ==========")

    for product in products:
        print("--------------------------------------")
        print("Product ID:", product["product_id"])
        print("Product Name:", product["product_name"])
        print("Price: ₱", product["price"])
        print("Available Stock:", product["stock"])

    print("======================================")


# =====================================
# 3. LOAD SAVED INVENTORY
# =====================================

def load_saved_inventory():

    if os.path.exists("inventory.json"):

        with open("inventory.json", "r") as file:
            return json.load(file)

    else:
        return load_inventory()


# =====================================
# 4. SAVE INVENTORY
# =====================================

def save_inventory():

    with open("inventory.json", "w") as file:
        json.dump(products, file, indent=4)

    print("Inventory saved successfully!")


# =====================================
# 5. LOAD TRANSACTIONS
# =====================================

def load_transactions():

    if os.path.exists("transactions.json"):

        with open("transactions.json", "r") as file:
            return json.load(file)

    else:
        return []


# =====================================
# 6. SAVE TRANSACTIONS
# =====================================

def save_transactions():

    with open("transactions.json", "w") as file:
        json.dump(transactions, file, indent=4)

    print("Transactions saved successfully!")


# =====================================
# 7. PURCHASE PRODUCTS
# =====================================

def purchase_products():

    purchased_items = []
    total = 0

    display_products()

    while True:
        try:
            product_id = input(
                "\nEnter Product ID (or DONE to finish): "
            ).strip().upper()

            if product_id == "DONE":
                break

            product = next(
                (p for p in products if p["product_id"] == product_id),
                None
            )

            if product is None:
                raise ValueError("Product does not exist.")

            quantity = int(input("Enter quantity: "))

            if quantity <= 0:
                raise ValueError("Quantity must be greater than zero.")

            if quantity > product["stock"]:
                raise ValueError("Insufficient stock.")

            subtotal = product["price"] * quantity

            purchased_items.append({
                "product_id": product["product_id"],
                "product_name": product["product_name"],
                "price": product["price"],
                "quantity": quantity,
                "subtotal": subtotal
            })

            product["stock"] -= quantity
            total += subtotal

            print("Product added successfully!")

        except ValueError as error:
            print("Invalid transaction:", error)
            continue

    if not purchased_items:
        print("\nNo products purchased.")
        return

    # Calculate discount

    if total >= 10000:
        discount_rate = 0.15
    elif total >= 5000:
        discount_rate = 0.10
    elif total >= 2000:
        discount_rate = 0.05
    else:
        discount_rate = 0

    discount = total * discount_rate
    final_total = total - discount

    # Generate receipt

    print("\n========== SALES RECEIPT ==========")

    for item in purchased_items:
        print("-----------------------------------")
        print("Product:", item["product_name"])
        print("Quantity:", item["quantity"])
        print("Price: ₱", item["price"])
        print("Subtotal: ₱", item["subtotal"])

    print("-----------------------------------")
    print("Total: ₱", total)
    print("Discount: ₱", discount)
    print("Final Total: ₱", final_total)
    print("===================================")

    # Save transaction

    transaction = {
        "items": purchased_items,
        "total": total,
        "discount": discount,
        "final_total": final_total
    }

    transactions.append(transaction)

    save_inventory()
    save_transactions()

    print("Transaction saved successfully!")


# =====================================
# 8. ADD STOCK
# =====================================

def add_stock():

    display_products()

    try:
        product_id = input(
            "\nEnter Product ID: "
        ).strip().upper()

        product = next(
            (p for p in products if p["product_id"] == product_id),
            None
        )

        if product is None:
            raise ValueError("Product does not exist.")

        quantity = int(input("Enter quantity to add: "))

        if quantity <= 0:
            raise ValueError("Quantity must be greater than zero.")

        product["stock"] += quantity

        save_inventory()

        print("Stock updated successfully!")

    except ValueError as error:
        print("Invalid input:", error)


# =====================================
# 9. SALES SUMMARY
# =====================================

def sales_summary():

    print("\n========== SALES SUMMARY ==========")

    total_sales = 0
    total_discount = 0
    total_transactions = len(transactions)
    total_items_sold = 0

    for transaction in transactions:

        total_sales += transaction["final_total"]
        total_discount += transaction["discount"]

        for item in transaction["items"]:
            total_items_sold += item["quantity"]

    print("Total Transactions:", total_transactions)
    print("Total Items Sold:", total_items_sold)
    print("Total Discounts: ₱", total_discount)
    print("Total Sales: ₱", total_sales)

    print("===================================")


# =====================================
# 10. INITIALIZE DATA
# =====================================

products = load_saved_inventory()
transactions = load_transactions()


# =====================================
# 11. MAIN MENU
# =====================================

while True:

    print("\n================================")
    print("   COMPUTER ACCESSORIES STORE")
    print("================================")
    print("1. Display Products")
    print("2. Purchase Products")
    print("3. Add Stock")
    print("4. View Sales Summary")
    print("5. Exit")
    print("================================")

    choice = input("Enter your choice: ")

    if choice == "1":

        display_products()

    elif choice == "2":

        purchase_products()

    elif choice == "3":

        add_stock()

    elif choice == "4":

        sales_summary()

    elif choice == "5":

        save_inventory()
        save_transactions()

        print("\nThank you for using the system!")
        break

    else:

        print("Invalid choice. Please try again.")
