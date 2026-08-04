import re
import tkinter as tk
from tkinter import messagebox
from database import database
from game.game import Game

components = []

password2_entry = None

def validate_input(login_input):
    inpt = login_input.strip()

    if not inpt:
        return False, "Fields cannot be empty or just spaces!"

    if not re.match(r"^\w+$", inpt):
        return False, "Input can only contain letters, numbers and underscores!"

    if len(inpt) < 3:
        return False, "Input has less than 3 characters!"

    if len(inpt) > 30:
        return False, "Input has more than 30 characters!"

    return True, ""

def login():
    username = username_entry.get()
    password = password_entry.get()

    is_ok, msg = validate_input(username)
    if not is_ok:
        messagebox.showerror("Username Error", msg)
        return

    is_ok, msg = validate_input(password)
    if not is_ok:
        messagebox.showerror("Password Error", msg)
        return

    if database.check_login(username, password):
        messagebox.showinfo("Success", "You were logged in!")
        root.destroy()

        game = Game(username)
        game.run()
    else:
        messagebox.showerror("Error","Wrong login!")


def signup():
    global password2_entry
    username = username_entry.get()
    password = password_entry.get()
    conf_pass = password2_entry.get()

    is_ok, msg = validate_input(username)
    if not is_ok:
        messagebox.showerror("Username Error", msg)
        return

    is_ok, msg = validate_input(password)
    if not is_ok:
        messagebox.showerror("Password Error", msg)
        return

    is_ok, msg = validate_input(conf_pass)
    if not is_ok:
        messagebox.showerror("Password Error", msg)
        return

    if password != conf_pass:
        messagebox.showerror("Error", "Passwords do not match!")
        return

    if database.create_user(username, password):
        messagebox.showinfo("Success","Account created! You can log in now.")

        username_entry.delete(0, tk.END)
        password_entry.delete(0, tk.END)
        password2_entry.delete(0, tk.END)
    else:
        messagebox.showerror("Error","Username already exists!")


def draw_login():
    login_button = tk.Button(root, text="Log in", command=login)
    login_button.pack(padx=5, pady=5)
    components.append(login_button)

def draw_register():
    global password2_entry
    password2_label = tk.Label(root, text="Confirm password: ")
    password2_label.pack()
    password2_entry = tk.Entry(root, show="*")
    password2_entry.pack(padx=5, pady=5)

    register_button = tk.Button(root, text="Sign up", command=signup)
    register_button.pack(padx=5, pady=5)

    components.append(password2_label)
    components.append(password2_entry)
    components.append(register_button)

def draw_ui():
    for i in components:
        i.destroy()
    components.clear()

    register = var.get()

    if register:
        draw_register()
    else:
        draw_login()

def show_login_window():
    global username_entry, password_entry, var, root

    root = tk.Tk()
    root.title("Login")
    root.geometry("300x250")
    root.resizable(False, False)

    username_label = tk.Label(root, text="Username:")
    username_label.pack()
    username_entry = tk.Entry(root)
    username_entry.pack(padx=5,pady=5)

    password_label = tk.Label(root, text="Password:")
    password_label.pack()
    password_entry = tk.Entry(root, show="*")
    password_entry.pack(padx=5,pady=5)

    var = tk.BooleanVar()
    register_checkbox = tk.Checkbutton(root, text="Register", variable=var, command=draw_ui)
    register_checkbox.pack(side="bottom", padx=5,pady=5)

    draw_ui()

    root.mainloop()


