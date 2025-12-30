import tkinter as tk
from tkinter import messagebox
import sqlite3

def remove_patient():
    patientID = entry_id.get()
    
    if not patientID:
        messagebox.showwarning("Input Error", "Please enter a Patient ID.")
        return

    try:
        # Connect to the SQLite database
        connection = sqlite3.connect(db_path)
        cursor = connection.cursor()

        # Check if the patient exists
        query = "SELECT * FROM Patient WHERE patientID = ?"
        cursor.execute(query, (patientID,))
        results = cursor.fetchall()

        if results:
            record_text = "\n".join(str(row) for row in results)
            confirm = messagebox.askyesno("Confirm Deletion",
                                          f"Matching record found:\n\n{record_text}\n\nDelete this patient?")
            if confirm:
                delete_query = "DELETE FROM Patient WHERE patientID = ?"
                cursor.execute(delete_query, (patientID,))
                connection.commit()
                messagebox.showinfo("Success", "Patient deleted.")
        else:
            messagebox.showinfo("Not Found", "No matching records found.")
    
    except sqlite3.Error as e:
        messagebox.showerror("Database Error", f"An error occurred: {e}")
    
    finally:
        if connection:
            connection.close()
        entry_id.delete(0, tk.END)

# Database path (can be changed to a dynamic field if needed)
db_path = "C:/Users/mackm/OneDrive/Desktop/CS2700/HMSDB_v1"

# Tkinter GUI setup
root = tk.Tk()
root.title("Remove Patient Record")

tk.Label(root, text="Enter Patient ID:").grid(row=0, column=0, padx=10, pady=10)
entry_id = tk.Entry(root, width=30)
entry_id.grid(row=0, column=1, padx=10, pady=10)

btn_delete = tk.Button(root, text="Remove Patient", command=remove_patient)
btn_delete.grid(row=1, column=0, columnspan=2, pady=10)

root.mainloop()
