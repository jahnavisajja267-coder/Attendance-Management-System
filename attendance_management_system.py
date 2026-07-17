from tkinter import *
from tkinter import ttk, messagebox

students = []

root = Tk()
root.title("Attendance Management System")
root.geometry("700x500")

# ---------- Functions ----------

def add_student():
    name = name_entry.get()

    if name == "":
        messagebox.showwarning("Warning", "Enter student name")
        return

    students.append([name, "Absent"])
    tree.insert("", END, values=(name, "Absent"))
    name_entry.delete(0, END)

def mark_present():
    selected = tree.selection()

    if not selected:
        messagebox.showwarning("Warning", "Select a student")
        return

    item = selected[0]
    values = tree.item(item, "values")

    tree.item(item, values=(values[0], "Present"))

def mark_absent():
    selected = tree.selection()

    if not selected:
        messagebox.showwarning("Warning", "Select a student")
        return

    item = selected[0]
    values = tree.item(item, "values")

    tree.item(item, values=(values[0], "Absent"))

# ---------- Heading ----------

Label(root,
      text="Attendance Management System",
      font=("Arial", 18, "bold")).pack(pady=10)

# ---------- Entry ----------

frame = Frame(root)
frame.pack()

Label(frame, text="Student Name:", font=("Arial", 12)).grid(row=0, column=0, padx=5)

name_entry = Entry(frame, width=30)
name_entry.grid(row=0, column=1)

Button(frame,
       text="Add Student",
       command=add_student,
       bg="lightgreen").grid(row=0, column=2, padx=10)

# ---------- Table ----------

tree = ttk.Treeview(root, columns=("Name", "Attendance"), show="headings", height=12)

tree.heading("Name", text="Student Name")
tree.heading("Attendance", text="Attendance")

tree.column("Name", width=300)
tree.column("Attendance", width=150)

tree.pack(pady=20)

# ---------- Buttons ----------

button_frame = Frame(root)
button_frame.pack()

Button(button_frame,
       text="Mark Present",
       command=mark_present,
       bg="lightblue",
       width=15).grid(row=0, column=0, padx=10)

Button(button_frame,
       text="Mark Absent",
       command=mark_absent,
       bg="tomato",
       width=15).grid(row=0, column=1, padx=10)

root.mainloop()