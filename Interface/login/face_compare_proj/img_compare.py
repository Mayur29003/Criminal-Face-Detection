import cv2
import numpy as np
import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
from skimage.metrics import structural_similarity as ssim

image1_path = None
image2_path = None
image1_label = None
image2_label = None

def compare_images(image1, image2):
    img1 = cv2.imread(image1)
    img2 = cv2.imread(image2)
    
    img1 = cv2.resize(img1, (300, 300))
    img2 = cv2.resize(img2, (300, 300))
    
    gray1 = cv2.cvtColor(img1, cv2.COLOR_BGR2GRAY)
    gray2 = cv2.cvtColor(img2, cv2.COLOR_BGR2GRAY)
    
    ssim_value = ssim(gray1, gray2)
    return ssim_value

def open_file(image_num):
    global image1_path, image2_path, image1_label, image2_label
    filename = filedialog.askopenfilename(
        initialdir="/Desktop/", 
        title="Select file", 
        filetypes=(("Image files", "*.png *.jpg *.jpeg"), ("All files", "*.*"))
    )
    if filename:
        if image_num == 1:
            image1_path = filename
            load_image(image1_label, filename)
        else:
            image2_path = filename
            load_image(image2_label, filename)

def load_image(label, filename):
    image = Image.open(filename)
    image = image.resize((300, 300))  # Ensure images fit in label space
    image = ImageTk.PhotoImage(image)
    label.config(image=image)
    label.image = image

def compare_images_gui():
    global image1_label, image2_label

    window = tk.Tk()
    window.title("Image Comparison")
    window.geometry("900x700")
    
    # === Load and set background image ===
    bg_image = Image.open("/home/mayur/Downloads/WhatsApp Unknown 2025-04-14 at 22.28.27/istockphoto-1352322853-612x612.jpg")
    bg_image = bg_image.resize((1920, 1080))
    bg_photo = ImageTk.PhotoImage(bg_image)

    bg_label = tk.Label(window, image=bg_photo)
    bg_label.place(x=0, y=0, relwidth=1, relheight=1)

    # === Style settings ===
    font_style = ("Helvetica", 14, "bold")
    button_style = {"font": font_style, "bg": "#1f4068", "fg": "#ffffff", "activebackground": "#16213e"}

    frame = tk.Frame(window, bg="#ffffff", bd=2, relief="ridge")
    frame.place(relx=0.5, rely=0.5, anchor='center')

    image1_label = tk.Label(frame, bg="#ffffff", bd=2, relief="sunken")
    image1_label.grid(row=0, column=0, padx=10, pady=10)

    image2_label = tk.Label(frame, bg="#ffffff", bd=2, relief="sunken")
    image2_label.grid(row=0, column=1, padx=10, pady=10)

    browse_button1 = tk.Button(frame, text="Browse Image 1", command=lambda: open_file(1), **button_style)
    browse_button1.grid(row=1, column=0, padx=10, pady=10)

    browse_button2 = tk.Button(frame, text="Browse Image 2", command=lambda: open_file(2), **button_style)
    browse_button2.grid(row=1, column=1, padx=10, pady=10)

    compare_button = tk.Button(frame, text="Compare Images", command=perform_comparison, bg="#27ae60", fg="#ffffff", font=font_style)
    compare_button.grid(row=2, column=0, columnspan=2, padx=10, pady=20)

    window.mainloop()

def perform_comparison():
    global image1_path, image2_path
    if image1_path and image2_path:
        similarity = compare_images(image1_path, image2_path)
        messagebox.showinfo("Comparison Result", f"Similarity Score: {similarity:.4f}")
    else:
        messagebox.showwarning("Missing Images", "Please select both images before comparing.")

if __name__ == "__main__":
    compare_images_gui()

