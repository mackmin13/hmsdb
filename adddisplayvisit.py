import sqlite3

def DisplayVisit(db_path):
    try:
        connection = sqlite3.connect(db_path)
        cursor = connection.cursor()

        cursor.execute("""
            SELECT patient.firstName, patient.lastName, patient.patientID, 
                   visit.visitDate, visit.visitLocation
            FROM patient
            INNER JOIN visit ON patient.patientID = visit.patientID
            ORDER BY patient.patientID
        """)

        rows = cursor.fetchall()

        if rows:
            print("Visit Table by Patient")
            for row in rows:
                print(row)
        else:
            print("Visit Table Empty")

    except sqlite3.Error as e:
        print(f"Error occurred: {e}")

    finally:
        if connection:
            connection.close()


database_path = "C:/Users/mackm/OneDrive/Desktop/CS2700/HMSDB_v1.db"

DisplayVisit(database_path)
