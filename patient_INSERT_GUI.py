import tkinter as tk
from tkinter import messagebox
import sqlite3

def submit_data():
    patient_id = entry_patientID.get()
    last_name = entry_lastName.get()
    first_name = entry_firstName.get()
    
    if not (patient_id and last_name and first_name):
        messagebox.showwarning("Input Error", "All fields must be filled out.")
        return
    
    # Insert data into database
    conn = sqlite3.connect("C:/Users/mackm/OneDrive/Desktop/CS2700/HMSDB_v1")
    cursor = conn.cursor()
    cursor.execute("INSERT INTO Patient (patientID, lastName, firstName) VALUES (?, ?, ?)", (patient_id, last_name, first_name))
    conn.commit()
    conn.close()
    
    messagebox.showinfo("Data Submitted", f"Patient ID: {patient_id}\nLast Name: {last_name}\nFirst Name: {first_name}")

# Create main windowr
oot = tk.Tk()
root.title("Patient Data Entry")

# Labels and Entry Fields
tk.Label(root, text="Patient ID:").grid(row=0, column=0, padx=10, pady=5, sticky="w")
entry_patientID = tk.Entry(root)
entry_patientID.grid(row=0, column=1, padx=10, pady=5)

tk.Label(root, text="Last Name:").grid(row=1, column=0, padx=10, pady=5, sticky="w")
entry_lastName = tk.Entry(root)
entry_lastName.grid(row=1, column=1, padx=10, pady=5)

tk.Label(root, text="First Name:").grid(row=2, column=0, padx=10, pady=5, sticky="w")
entry_firstName = tk.Entry(root)
entry_firstName.grid(row=2, column=1, padx=10, pady=5)

# Submit Button
tk.Button(root, text="Submit", command=submit_data).grid(row=3, column=0, columnspan=2, pady=10)

# Run the application
root.mainloop()
