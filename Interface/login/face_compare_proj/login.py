import tkinter
from tkinter import messagebox
from PIL import Image, ImageTk 
from subprocess import *

window = tkinter.Tk()
window.title("ACCESS FORM")
window.geometry("1920x1080")
window.configure(bg='#1e1e2f') 

# Load and place the full-screen background image
bg_image = Image.open("/home/mayur/Desktop/Interface/face-recognition-7oq47g6mc1vw9q6z.jpg")
bg_image = bg_image.resize((1920, 1080))
bg_photo = ImageTk.PhotoImage(bg_image)

bg_label = tkinter.Label(window, image=bg_photo)
bg_label.place(x=0, y=0, relwidth=1, relheight=1)

def login():
    username = "mayur"
    password = "2903"
    if username_entry.get() == username and password_entry.get() == password:
        messagebox.showinfo("Login Successful", f"Welcome, {username}")
        call(["python3", "dashboard.py"])
        window.destroy()
    else:
        messagebox.showerror("Login Failed", "Please enter valid credentials")

# Frame setup in the center (on top of bg)
frame = tkinter.Frame(bg='#2a2a3d')
frame.place(relx=0.5, rely=0.5, anchor='center')

# Widgets
login_label = tkinter.Label(
    frame, text="Login", bg='#2a2a3d', fg='#00ffff', font=('Arial', 30, 'bold'))
username_label = tkinter.Label(
    frame, text="Username", bg='#2a2a3d', fg='#ffffff', font=('Arial', 16))
username_entry = tkinter.Entry(frame, font=('Arial', 16))
password_label = tkinter.Label(
    frame, text="Password", bg='#2a2a3d', fg='#ffffff', font=('Arial', 16))
password_entry = tkinter.Entry(frame, show="*", font=('Arial', 16))
login_button = tkinter.Button(
    frame, text="Login", bg='#00bfff', fg='#ffffff', font=('Arial', 14),
    activebackground='#00ffff', command=login)

# Layout Grid
login_label.grid(row=0, column=0, columnspan=2, pady=(10, 20))
username_label.grid(row=1, column=0, padx=10, pady=10, sticky='e')
username_entry.grid(row=1, column=1, padx=10, pady=10)
password_label.grid(row=2, column=0, padx=10, pady=10, sticky='e')
password_entry.grid(row=2, column=1, padx=10, pady=10)
login_button.grid(row=3, column=0, columnspan=2, pady=20)

window.mainloop()

