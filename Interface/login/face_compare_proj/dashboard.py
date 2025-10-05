import tkinter as tk
from PIL import Image, ImageTk
import subprocess

def launch_chatbox():
    subprocess.run(["python3", "chatbox.py"])
    window.destroy()

def launch_img_compare():
    subprocess.run(["python3", "img_compare.py"])
    window.destroy()

def launch_crim_reg():
    subprocess.run(["python3", "cri_reg.py"])
    window.destroy()

def launch_crim_show():
    subprocess.run(["python3", "show.py"])
    window.destroy()

# Initialize main window
window = tk.Tk()
window.title("Dashboard")
window.geometry("1920x1080")
window.resizable(False, False)

# Load and set background image
bg_image = Image.open("/home/mayur/Downloads/WhatsApp Unknown 2025-04-14 at 22.28.27/istockphoto-1143362240-612x612.jpg") 
bg_image = bg_image.resize((1920, 1080))
bg_photo = ImageTk.PhotoImage(bg_image)

bg_label = tk.Label(window, image=bg_photo)
bg_label.place(x=0, y=0, relwidth=1, relheight=1)

# Frame in center for buttons and title
frame = tk.Frame(window, bg='#000000', bd=0)
frame.place(relx=0.5, rely=0.5, anchor='center')

# Title
title_label = tk.Label(
    frame, 
    text="CRIMINAL FACE DETECTION", 
    font=("Helvetica", 36, "bold"), 
    bg="#000000", 
    fg="#00FFC6",
    pady=40
)
title_label.pack()

# Button style
button_style = {
    "bg": "#1F1F1F",
    "fg": "#FFFFFF",
    "activebackground": "#00FFC6",
    "activeforeground": "#000000",
    "font": ("Helvetica", 18, "bold"),
    "width": 30,
    "height": 2,
    "bd": 0
}

# Buttons
tk.Button(frame, text="Criminal Registration", command=launch_crim_reg, **button_style).pack(pady=20)
tk.Button(frame, text="Criminal Data Show", command=launch_crim_show, **button_style).pack(pady=20)
tk.Button(frame, text="Image Recognition", command=launch_img_compare, **button_style).pack(pady=20)
tk.Button(frame, text="Chat-Box", command=launch_chatbox, **button_style).pack(pady=20)

window.mainloop()

