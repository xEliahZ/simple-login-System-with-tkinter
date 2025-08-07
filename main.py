import tkinter as tk
import json
import os
from tkinter import messagebox
import hashlib

# Create the main window
root = tk.Tk()
root.title("Login & Register")
root.geometry("400x300")

# Create separate frames for login and register views
login_frame = tk.Frame(root)
register_frame = tk.Frame(root)

# Hashing function for secure password storage
def hash_password(password: str) -> str:
    hashed = hashlib.sha256(password.encode('utf-8')).hexdigest()
    return hashed

# Clears the input fields in the register form
def clear_R():
    email_R.delete(0, tk.END)
    password_R.delete(0, tk.END)
    password_RR.delete(0, tk.END)

# Handles the registration process
def register_func():
    email = email_R.get()
    password = password_R.get()
    password_r = password_RR.get()

    # Check that all fields are filled
    if not email or not password or not password_r:
        messagebox.showerror("Error", "Please fill out all fields.")
        return

    # Check if passwords match
    if password_r != password:
        messagebox.showerror("Error", "Passwords do not match.")
        return

    # Load users from JSON file if it exists
    if os.path.exists("login.json"):
        with open("login.json", "r", encoding='utf-8') as f:
            try:
                users = json.load(f)
            except json.JSONDecodeError:
                users = []
    else:
        users = []

    # Check if email is already registered
    for user in users:
        if user['Email'] == email:
            messagebox.showerror("Error", "This email is already in use!")
            clear_R()
            return

    # Hash the password
    password_hash = hash_password(password)

    # Create a new user dictionary
    new_user = {
        "Email": email,
        "Passwort": password_hash
    }

    # Add the new user and save to JSON
    users.append(new_user)
    with open("login.json", "w", encoding='utf-8') as f:
        json.dump(users, f, ensure_ascii=False, indent=4)

    messagebox.showinfo("Success", "You have successfully registered!")
    clear_R()

# Handles the login process
def login_func():
    email = email_L.get()
    password = password_L.get()

    if os.path.exists("login.json"):
        with open("login.json", "r", encoding='utf-8') as f:
            try:
                users = json.load(f)
            except json.JSONDecodeError:
                users = []
    else:
        users = []

    if not email or not password:
        messagebox.showerror("Error", "Please fill in all fields!")
        return

    # Hash the entered password
    password_hash = hash_password(password)

    # Check credentials
    for user in users:
        if user['Email'] == email and user['Passwort'] == password_hash:
            messagebox.showinfo("Success", "You have successfully logged in!")
            return

    messagebox.showerror("Error", "Incorrect email or password!")

# Toggle visibility for register password field
def show_password_R():
    if password_R.cget('show') == '':
        password_R.config(show='●')
        show_password_btn.config(text="Show Password")
    else:
        password_R.config(show='')
        show_password_btn.config(text="Hide Password")

# Toggle visibility for login password field
def show_password_L():
    if password_L.cget('show') == '':
        password_L.config(show='●')
        show_password_btn_L.config(text="Show Password")
    else:
        password_L.config(show='')
        show_password_btn_L.config(text="Hide Password")

# ========================
# LOGIN VIEW
# ========================
tk.Label(login_frame, text="Login", font=("Arial", 16)).pack(pady=10)

tk.Label(login_frame, text="Email").pack()
email_L = tk.Entry(login_frame)
email_L.pack()

tk.Label(login_frame, text="Password").pack()
password_L = tk.Entry(login_frame, show="●")
password_L.pack()
show_password_btn_L = tk.Button(login_frame, text="Show Password", command=show_password_L)
show_password_btn_L.pack(pady=10)

tk.Button(login_frame, text="Login", command=login_func).pack(pady=10)

# Switch to register view
tk.Button(login_frame, text="Switch to Register", command=lambda: show_frame(register_frame)).pack()

# ========================
# REGISTER VIEW
# ========================
tk.Label(register_frame, text="Register", font=("Arial", 16)).pack(pady=10)

tk.Label(register_frame, text="Email").pack()
email_R = tk.Entry(register_frame)
email_R.pack()

tk.Label(register_frame, text="Password").pack()
password_R = tk.Entry(register_frame, show="●")
password_R.pack()
show_password_btn = tk.Button(register_frame, text="Show Password", command=show_password_R)
show_password_btn.pack(pady=10)

tk.Label(register_frame, text="Repeat Password").pack()
password_RR = tk.Entry(register_frame, show="●")
password_RR.pack()

tk.Button(register_frame, command=register_func, text="Register").pack(pady=10)

# Switch to login view
tk.Button(register_frame, text="Back to Login", command=lambda: show_frame(login_frame)).pack()

# ========================
# Frame switching function
# ========================
def show_frame(frame):
    login_frame.pack_forget()
    register_frame.pack_forget()
    frame.pack(fill="both", expand=True)

# ========================
# Start with login view
# ========================
show_frame(login_frame)

# Start the Tkinter main loop
root.mainloop()
