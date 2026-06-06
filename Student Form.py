# for Student Regestrition Form

from tkinter import *
from tkinter import messagebox

root = Tk()
root.title("Student Registration Form")
root.geometry("500x500")

# Variables
name_var = StringVar()
roll_var = StringVar()
gender_var = StringVar()
course_var = StringVar()
check_var = IntVar()

# Heading
Label(root, text="Student Registration Form",
      font=("Arial", 16, "bold")).pack(pady=10)

# Name
Label(root, text="Name").pack()
Entry(root, textvariable=name_var, width=40).pack()

# Roll Number
Label(root, text="Roll Number").pack()
Entry(root, textvariable=roll_var, width=40).pack()

# Gender
Label(root, text="Gender").pack()

Frame_gender = Frame(root)
Frame_gender.pack()

Radiobutton(Frame_gender, text="Male",
            variable=gender_var, value="Male").pack(side=LEFT)

Radiobutton(Frame_gender, text="Female",
            variable=gender_var, value="Female").pack(side=LEFT)

Radiobutton(Frame_gender, text="Other",
            variable=gender_var, value="Other").pack(side=LEFT)

# Course
Label(root, text="Course").pack()
Entry(root, textvariable=course_var, width=40).pack()

# Address
Label(root, text="Address").pack()
address_text = Text(root, height=4, width=30)
address_text.pack()

# Checkbutton
Checkbutton(
    root,
    text="I confirm that all the above information is correct",
    variable=check_var
).pack(pady=10)


def submit():
    if check_var.get() == 0:
        messagebox.showwarning(
            "Warning",
            "Please confirm that all information is correct."
        )
        return

    # New Window
    new_window = Toplevel()
    new_window.title("Student Details")
    new_window.geometry("400x300")

    address = address_text.get("1.0", END)

    Label(new_window, text="Student Information",
          font=("Arial", 14, "bold")).pack(pady=10)

    Label(new_window, text=f"Name: {name_var.get()}").pack()
    Label(new_window, text=f"Roll Number: {roll_var.get()}").pack()
    Label(new_window, text=f"Gender: {gender_var.get()}").pack()
    Label(new_window, text=f"Course: {course_var.get()}").pack()
    Label(new_window, text=f"Address: {address}").pack()




Button(root, text="Submit", command=submit,
       bg="lightgreen").pack(pady=15)



root.mainloop()