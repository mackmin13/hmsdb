import tkinter as tk

def invoke_patient("python", ):
    
root = tk.Tk()
root.title ("Switchboard")

add_patient = tk.Button(root,text = "Add patient", command = invoke_patient)
add_patient.pack(pady = 20)

root.mainloop()
echo "# hmsdb" >> README.md
git init
git add README.md
git commit -m "first commit"
git branch -M main
git remote add origin https://github.com/mackmin13/hmsdb.git
git push -u origin main

