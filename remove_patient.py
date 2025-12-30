import sqlite3

def remove_patient(db_path):
     try:
          # connect to db
          connection = sqlite3.connect(db_path)
          cursor = connection.cursor()
        
          # getting input for the patient info
          patientID = input("Enter the patient's ID: ")
          query = "SELECT * FROM Patient WHERE patientID = ?"
          cursor.execute (query, (patientID,))
        
          results = cursor.fetchall()
        
         # checking for matching patient
          if results:
               print("Matching record found: ")
               for row in results:
                    print(row)

          else:
               print("No matching records found. ")
               return 
          # checking if this is the correct patient
          removePatient =  input("Are you sure you want to delete this patient? (Yes/No): ")
         
         # removing patient
          if removePatient.lower() == "yes":  
               delete_query = ("DELETE FROM Patient WHERE patientID = ?")
               cursor.execute(delete_query, (patientID,))
               connection.commit()
               print("Patient Deleted. ")
     except sqlite3.Error as e:
          print(f"Error occurred: {e}")
     finally:
          if connection:
               connection.close()
database_path = "C:/Users/mackm/OneDrive/Desktop/CS2700/HMSDB_v1"
remove_patient(database_path)

              
        
