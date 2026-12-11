import sqlite3

conn = sqlite3.connect('sales_data.db')
cursor = conn.cursor()

def view_sales_data():
    cursor.execute("SELECT * FROM sales")
    sales_data = cursor.fetchall()
    if not sales_data:
        print("No sales data found.")
        return
    print("Sales Data:")
    for row in sales_data:
        print(row)

def add_sales_data():
    print("Enter the following details to add new sales data:")
    product_name = input("Product Name: ")
    quantity_sold = int(input("Quantity Sold: "))
    sale_date = input("Sale Date (YYYY-MM-DD): ")
    cursor.execute("INSERT INTO sales (product_name, quantity_sold, sale_date) VALUES (?, ?, ?)",
                   (product_name, quantity_sold, sale_date))
    conn.commit()
    print("Sales data added successfully.")

def update_sales_data():
    print("Enter the ID of the sales data you want to update:")
    sale_id = int(input("Sale ID: "))
    cursor.execute("SELECT * FROM sales WHERE id = ?", (sale_id,))
    sale_data = cursor.fetchone()
    if not sale_data:
        print("Sales data not found.")
        return
    print(f"Current Data: {sale_data}")
    product_name = input("New Product Name (leave blank to keep current): ")
    quantity_sold = input("New Quantity Sold (leave blank to keep current): ")
    sale_date = input("New Sale Date (YYYY-MM-DD, leave blank to keep current): ")
    
    if product_name:
        cursor.execute("UPDATE sales SET product_name = ? WHERE id = ?", (product_name, sale_id))
    if quantity_sold:
        cursor.execute("UPDATE sales SET quantity_sold = ? WHERE id = ?", (int(quantity_sold), sale_id))
    if sale_date:
        cursor.execute("UPDATE sales SET sale_date = ? WHERE id = ?", (sale_date, sale_id))
    
    conn.commit()
    print("Sales data updated successfully.")

def delete_sales_data():
    print("Enter the ID of the sales data you want to delete:")
    sale_id = int(input("Sale ID: "))
    cursor.execute("SELECT * FROM sales WHERE id = ?", (sale_id,))
    sale_data = cursor.fetchone()
    if not sale_data:
        print("Sales data not found.")
        return
    cursor.execute("DELETE FROM sales WHERE id = ?", (sale_id,))
    conn.commit()
    print("Sales data deleted successfully.")

def create_sales_table():
    cursor.execute('''CREATE TABLE IF NOT EXISTS sales (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        product_name TEXT NOT NULL,
                        quantity_sold INTEGER NOT NULL,
                        sale_date TEXT NOT NULL)''')
    conn.commit()
