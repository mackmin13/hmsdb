import sqlite3
def add_order(db_path):
    try:
        # Connect to the HMSDB
        connection = sqlite3.connect(db_path)
        cursor = connection.cursor()
        # Enter the values to search for the correct order to update
        orderType = input("Enter an order type: ")
        orderDate = input("Enter an order date: ")
        patientID = input("Enter a patient ID: ")
        # Find the order
        query = "SELECT * FROM orders WHERE orderType = ? AND orderDate = ? AND patientID = ?"
        cursor.execute(query, (orderType, orderDate, patientID))
        # Fetch and display the results
        results = cursor.fetchall()
        if results:
            print("Matching records found:")
            for row in results:
                print(row)
        else:
            print("No matching records found.")
        # Let's update the order type
        newOrderType = input("Enter new order type ")
        query = "UPDATE orders SET orderType = ? WHERE orderType = ? AND orderDate = ? AND patientID = ?"
        cursor.execute(query, (newOrderType, orderType, orderDate, patientID))
        # Make the newly updated order permanent
        connection.commit()
        print("Transaction Completed")
    except sqlite3.Error as e:
        print(f"Error occurred: {e}")
    finally:
        if connection:
            connection.close()
            database_path = "C:/Users/mackm/OneDrive/Desktop/CS2700/HMSDB_v1"
            add_order(database_path)
