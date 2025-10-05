import tkinter as tk

def submit():
    # Function to handle submit button click
    text = text_box.get("1.0", "end-1c")  # Get text from the text box
    print("Submitted Text:", text)

# Create main window
root = tk.Tk()
root.title("ChatBox")
root.geometry("600x400")
root.configure(bg='#ddeeff')  # Light blue background

# Create a frame with a raised 3D-like border
frame = tk.Frame(root, bg='#ffffff', padx=20, pady=20, relief='raised', bd=10)
frame.place(relx=0.5, rely=0.5, anchor='center')

# Label for the text box
login_label = tk.Label(frame, text="Enter Query", bg='#ffffff', fg='#2c3e50', font=('Segoe UI', 20, 'bold'))
login_label.pack(pady=10)

# Create text box for input (like a chatbox)
text_box = tk.Text(frame, width=40, height=8, font=('Segoe UI', 12), bd=4, relief='sunken',
                   bg='#f0f8ff', fg='#2c3e50', wrap=tk.WORD)
text_box.pack(pady=10)

# Create submit button with a raised effect
submit_button = tk.Button(frame, text="Submit", command=submit,
                          font=('Segoe UI', 14, 'bold'), bg='#4CAF50', fg='white',
                          relief='raised', bd=5, activebackground='#45a049')
submit_button.pack(pady=10)

# Run the main event loop
root.mainloop()

