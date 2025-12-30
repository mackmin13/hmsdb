import sqlite3
def add_order(db_path):
    try:
        # Connect tothe HMSDB
        connection = sqlite3.connection(db_path)
        cursor = connectioncursor()
    # set values for a new order
        orderType = input("Enter an order type:")
        orderDate = input("Enter an order date: ")
        patientID = input("Enter a patient ID:")

        cursor.execute("INSERT INTO orders(orderType, orderDate, patientID)\
        VALUES(?,?,?)" , (orderType,orderDate,patientID))

        connection.commit()
        print("Transaction Completed")
    except sqlite.Error as e:
        print(f"Error occurrd : {e}")

    finally:
        if connection:
            connection.close()

    database_path = "C:/Users/mackm/OneDrive/Desktop/CS2700/HMSDB_v1"
    add_order(database_path)
    
