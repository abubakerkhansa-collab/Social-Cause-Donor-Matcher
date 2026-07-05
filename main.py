import tkinter as tk
from tkinter import ttk, messagebox
import json
import os

# -----------------------------
# Main Window
# -----------------------------
root = tk.Tk()
root.title("Social Cause Donor Matcher")
root.geometry("900x650")
root.configure(bg="#FCE4EC")   # Light pink background
root.resizable(False, False)

# -----------------------------
# NGO Data List
# -----------------------------
ngo_list = []
# -----------------------------
# Add NGO Function
# -----------------------------
def add_ngo():
    name = ngo_name.get()
    category = ngo_category.get()
    city = ngo_city.get()

    if name == "" or city == "":
        messagebox.showerror("Error", "Please fill all NGO details.")
        return

    ngo = {
        "name": name,
        "category": category,
        "city": city
    }

    ngo_list.append(ngo)

    messagebox.showinfo("Success", "NGO Added Successfully!")

    ngo_name.delete(0, tk.END)
    ngo_city.delete(0, tk.END)
    # -----------------------------
# Find Match Function
# -----------------------------
def find_match():

    output.delete(1.0, tk.END)

    donor = donor_name.get()
    interest_selected = interest.get()
    city = donor_city.get()

    if donor == "" or city == "":
        messagebox.showerror("Error", "Please enter donor details.")
        return

    found = False

    output.insert(tk.END, f"Donor: {donor}\n")
    output.insert(tk.END, f"Interest: {interest_selected}\n")
    output.insert(tk.END, f"City: {city}\n\n")

    output.insert(tk.END, "Matching NGOs\n")
    output.insert(tk.END, "-"*40 + "\n")

    for ngo in ngo_list:

        if ngo["category"] == interest_selected and ngo["city"].lower() == city.lower():

            found = True

            output.insert(
                tk.END,
                f"NGO Name : {ngo['name']}\n"
                f"Category : {ngo['category']}\n"
                f"City     : {ngo['city']}\n\n"
            )

    if not found:
        output.insert(
            tk.END,
            "❌ No matching NGO found.\n"
        )
        # -----------------------------
# Clear Function
# -----------------------------
def clear_fields():

    donor_name.delete(0, tk.END)
    donor_city.delete(0, tk.END)

    ngo_name.delete(0, tk.END)
    ngo_city.delete(0, tk.END)

    interest.current(0)
    ngo_category.current(0)

    output.delete(1.0, tk.END)

# -----------------------------
# Title
# -----------------------------
title = tk.Label(
    root,
    text="🌸 Social Cause Donor Matcher 🌸",
    font=("Arial", 20, "bold"),
    bg="#FCE4EC",
    fg="#C2185B"
)
title.pack(pady=10)

# -----------------------------
# Donor Frame
# -----------------------------
donor_frame = tk.LabelFrame(
    root,
    text="Donor Information",
    font=("Arial", 12, "bold"),
    bg="#FFF0F5",
    padx=10,
    pady=10
)
donor_frame.pack(fill="x", padx=20, pady=10)

tk.Label(donor_frame, text="Donor Name:", bg="#FFF0F5").grid(row=0, column=0, padx=5, pady=5)

donor_name = tk.Entry(donor_frame, width=30)
donor_name.grid(row=0, column=1)

tk.Label(donor_frame, text="Interest:", bg="#FFF0F5").grid(row=1, column=0)

categories = [
    "Education",
    "Health",
    "Food",
    "Environment",
    "Animals",
    "Women Empowerment",
    "Child Welfare",
    "Disaster Relief"
]

interest = ttk.Combobox(donor_frame, values=categories, width=27)
interest.grid(row=1, column=1)
interest.current(0)

tk.Label(donor_frame, text="City:", bg="#FFF0F5").grid(row=2, column=0)

donor_city = tk.Entry(donor_frame, width=30)
donor_city.grid(row=2, column=1)

# -----------------------------
# NGO Frame
# -----------------------------
ngo_frame = tk.LabelFrame(
    root,
    text="NGO Information",
    font=("Arial",12,"bold"),
    bg="#FFF0F5",
    padx=10,
    pady=10
)
ngo_frame.pack(fill="x", padx=20, pady=10)

tk.Label(ngo_frame,text="NGO Name:",bg="#FFF0F5").grid(row=0,column=0,padx=5,pady=5)

ngo_name=tk.Entry(ngo_frame,width=30)
ngo_name.grid(row=0,column=1)

tk.Label(ngo_frame,text="Category:",bg="#FFF0F5").grid(row=1,column=0)

ngo_category=ttk.Combobox(ngo_frame,values=categories,width=27)
ngo_category.grid(row=1,column=1)
ngo_category.current(0)

tk.Label(ngo_frame,text="City:",bg="#FFF0F5").grid(row=2,column=0)

ngo_city=tk.Entry(ngo_frame,width=30)
ngo_city.grid(row=2,column=1)
# -----------------------------
# Buttons
# -----------------------------

button_frame = tk.Frame(root, bg="#FCE4EC")
button_frame.pack(pady=10)

add_btn = tk.Button(
    button_frame,
    text="Add NGO",
    command=add_ngo,
    bg="#EC407A",
    fg="white",
    font=("Arial",11,"bold"),
    width=15
)
add_btn.grid(row=0,column=0,padx=10)

match_btn = tk.Button(
    button_frame,
    text="Find Match",
    command=find_match,
    bg="#8E24AA",
    fg="white",
    font=("Arial",11,"bold"),
    width=15
)
match_btn.grid(row=0,column=1,padx=10)

clear_btn = tk.Button(
    button_frame,
    text="Clear",
    command=clear_fields,
    bg="#42A5F5",
    fg="white",
    font=("Arial",11,"bold"),
    width=15
)
clear_btn.grid(row=0,column=2,padx=10)

# -----------------------------
# Output Box
# -----------------------------

output = tk.Text(
    root,
    width=90,
    height=12,
    font=("Arial",10)
)

output.pack(padx=20,pady=10)
root.mainloop()