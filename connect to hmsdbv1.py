import sqlite3
def fetch_all_patients(db_path):
    try:
        connection = sqlite3.connect(db_path)
        cursor = connection.cursor()
        cursor.execute("INSERT INTO visit (visitDate, visitLocation, patientID)
                       values ("2/12/2025", "CLE", "123456789")")
        cursor.execute("SELECT")
        rows = cursor.fetchall()
        if rows:
            print ("Patient Table")
            for row in rows:
                print(row)
        else:
            print("Patient Table Empty")
    except sqlite3.Error as e:
        print(f"error occurred : {e}")
    finally:
        if connection:
            connection.close()

database_path = "C:/Users/mackm/OneDrive/Desktop/CS2700/HMSDB_v1"
fetch_all_patients(database_path)
