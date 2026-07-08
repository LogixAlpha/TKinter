import tkinter as tk
from tkinter import messagebox

def show_popup():
    # Retrieve text from the input field
    user_text = entry.get()
    
    # Display the text in a standard info pop-up dialog
    messagebox.showinfo("Enter Text", user_text)

# Create the main application window
root = tk.Tk()
root.title("Text Displayer")
root.geometry("300x150")

# Create and pack a label
label = tk.Label(root, text="Enter text:" , cursor='')
label.pack(pady=10)

# Create and pack the text entry field
entry = tk.Entry(root, width=30)
entry.pack(pady=5)

# Create and pack the submission button
button = tk.Button(root, text="Show Text ", command=show_popup)
button.pack(pady=15)

# Start the application event loop
root.mainloop()
