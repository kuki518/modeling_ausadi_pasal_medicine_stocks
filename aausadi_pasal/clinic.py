import datetime

# -------- Read File --------
def read_file():
    medicines = []
    file = open("inventory.txt", "r")
    
    for line in file:
        data = line.strip().split(", ")
        
        med = {
            "name": data[0],
            "brand": data[1],
            "stock": int(data[2]),
            "price_tab": int(data[3]),
            "price_strip": int(data[4]),
            "per_strip": int(data[5])
        }
        
        medicines.append(med)
    
    file.close()
    return medicines


# -------- Write File --------
def write_file(medicines):
    file = open("inventory.txt", "w")
    
    for m in medicines:
        line = m["name"] + ", " + m["brand"] + ", " + str(m["stock"]) + ", " + str(m["price_tab"]) + ", " + str(m["price_strip"]) + ", " + str(m["per_strip"]) + "\n"
        file.write(line)
    
    file.close()


# -------- Display --------
def display(medicines):
    print("\nMedicines:")
    for i in range(len(medicines)):
        m = medicines[i]
        print(i+1, m["name"], "-", m["brand"], "| Stock:", m["stock"])


# -------- Sell --------
def sell(medicines):
    display(medicines)
    
    choice = int(input("Choose medicine number: ")) - 1
    m = medicines[choice]
    
    unit = input("Tablet or Strip (t/s): ")
    qty = int(input("Enter quantity: "))
    customer = input("Customer name: ")
    
    total = 0
    discount = 0
    
    if unit == "t":
        if qty > m["stock"]:
            print("Not enough stock")
            return
        
        total = qty * m["price_tab"]
        m["stock"] = m["stock"] - qty
    
    elif unit == "s":
        tablets = qty * m["per_strip"]
        
        if tablets > m["stock"]:
            print("Not enough stock")
            return
        
        total = qty * m["price_strip"]
        
        if qty >= 2:
            discount = total * 0.05
            total = total - discount
        
        m["stock"] = m["stock"] - tablets
    
    else:
        print("Wrong unit")
        return
    
    print("Total price:", total)
    
    # SIMPLE invoice (same file always)
    file = open("sale_invoice.txt", "w")
    file.write("SALE INVOICE\n")
    file.write("Medicine: " + m["name"] + "\n")
    file.write("Customer: " + customer + "\n")
    file.write("Quantity: " + str(qty) + "\n")
    file.write("Discount: " + str(discount) + "\n")
    file.write("Total: " + str(total) + "\n")
    file.close()
    
    print("Invoice saved.")


# -------- Restock --------
def restock(medicines):
    display(medicines)
    
    choice = int(input("Choose medicine number: ")) - 1
    m = medicines[choice]
    
    qty = int(input("Enter tablets to add: "))
    supplier = input("Supplier name: ")
    
    m["stock"] = m["stock"] + qty
    
    total = qty * m["price_tab"]
    
    file = open("restock_invoice.txt", "w")
    file.write("RESTOCK INVOICE\n")
    file.write("Medicine: " + m["name"] + "\n")
    file.write("Supplier: " + supplier + "\n")
    file.write("Quantity: " + str(qty) + "\n")
    file.write("Total: " + str(total) + "\n")
    file.close()
    
    print("Restock done.")


# -------- Main --------
def main():
    medicines = read_file()
    
    while True:
        print("\n1. Display")
        print("2. Sell")
        print("3. Restock")
        print("4. Exit")
        
        choice = input("Enter choice: ")
        
        if choice == "1":
            display(medicines)
        elif choice == "2":
            sell(medicines)
        elif choice == "3":
            restock(medicines)
        elif choice == "4":
            write_file(medicines)
            print("Exit program")
            break
        else:
            print("Invalid choice")


main()