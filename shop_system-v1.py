import tkinter as tk
from tkinter import simpledialog
import csv

products = {
    "FIFA 2023": 15, "FIFA 2024": 18, "FIFA 2025": 25, "FIFA 2026": 55,
    "PES 2024": 14, "PES 2025": 19, "PES 2026": 65,
    "Compte Netflix": 25, "Comptes Spotify": 17,
    "Comptes Shahid": 24, "Comptes Bein Sports": 93,
    "coin free fire": 1, "coin Pes mobile": 1,
    "followrs Instagrame": 10, "Followers Youtube": 15,
    "Followers Tiktok": 18, "Followers Facebooke": 12,
    "Comptes Merch by Amazon": 250,
    "Comptes Steam": 150,
    "Compte Adobe full Packs": 350
}

sales = []
product_buttons = []

def save_sales():
    with open("sales.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Product", "Quantity", "Total"])
        for s in sales:
            writer.writerow(s)

    status_label.config(text="Saved to sales.csv ", fg="green")


def update_total():
    total = sum([s[2] for s in sales])
    total_label.config(text=f"Total Sales: {total} $")



def sell_product(product_name):
    qty = simpledialog.askinteger(
        "Quantity",
        f"Enter quantity for {product_name}:",
        minvalue=1
    )

    if qty is None:
        return

    total = products[product_name] * qty
    sales.append([product_name, qty, total])

    status_label.config(
        text=f"Sold {qty} x {product_name} = {total} $",
        fg="blue"
    )

    update_total()

def delete_last_sale():
    if not sales:
        status_label.config(text="No sales to delete", fg="red")
        return

    removed = sales.pop()
    status_label.config(
        text=f"Deleted: {removed[0]}",
        fg="red"
    )
    update_total()

def search_product(*args):
    keyword = search_var.get().lower()

    for name, btn in product_buttons:
        if keyword in name.lower():
            btn.grid()
        else:
            btn.grid_remove()

def open_shop():
    login_window.destroy()

    global total_label, status_label, search_var

    shop = tk.Tk()
    shop.title("Big POS Shop")
    shop.geometry("900x650")
    shop.configure(bg="#f4f6f8")

    tk.Label(
        shop,
        text="BIG POS SHOP",
        bg="#f4f6f8",
        fg="#1f3c88",
        font=("Arial", 20, "bold")
    ).pack(pady=10)

    total_label = tk.Label(
        shop,
        text="Total Sales: 0 $",
        bg="#f4f6f8",
        fg="#059E05",
        font=("Arial", 16, "bold")
    )
    total_label.pack()

    status_label = tk.Label(
        shop,
        text="",
        bg="#f4f6f8",
        font=("Arial", 12)
    )
    status_label.pack(pady=5)

    search_var = tk.StringVar()
    search_var.trace("w", search_product)

    tk.Entry(
        shop,
        textvariable=search_var,
        font=("Arial", 12),
        width=35
    ).pack(pady=10)

    frame = tk.Frame(shop, bg="#f4f6f8")
    frame.pack()

    row = 0
    col = 0

    for prod, price in products.items():
        btn = tk.Button(
            frame,
            text=f"{prod}\n${price}",
            bg="#2D89EF",
            fg="white",
            activebackground="#1b5fbf",
            activeforeground="white",
            font=("Arial", 12, "bold"),
            width=16,
            height=3,
            relief="flat",
            bd=0,
            command=lambda p=prod: sell_product(p)
        )

        btn.grid(row=row, column=col, padx=6, pady=6)

        product_buttons.append((prod, btn))

        col += 1
        if col == 4:
            col = 0
            row += 1

    bottom_frame = tk.Frame(shop, bg="#f4f6f8")
    bottom_frame.pack(pady=15)

    tk.Button(
        bottom_frame,
        text="Save CSV",
        bg="#28a745",
        fg="white",
        font=("Arial", 12, "bold"),
        width=15,
        command=save_sales
    ).grid(row=0, column=0, padx=10)

    tk.Button(
        bottom_frame,
        text="Delete Last Sale",
        bg="#dc3545",
        fg="white",
        font=("Arial", 12, "bold"),
        width=18,
        command=delete_last_sale
    ).grid(row=0, column=1, padx=10)

    shop.mainloop()

def login():
    user = user_entry.get()
    password = pass_entry.get()

    if user == "rayane" and password == "azert":
        open_shop()
    else:
        login_error.config(text="Wrong login ", fg="red")

login_window = tk.Tk()
login_window.title("Login Big POS")
login_window.geometry("450x400")
login_window.configure(bg="#f0f8ff")

tk.Label(login_window, text="Username",
         bg="#f0f8ff", fg="#00008b",
         font=("Arial", 12, "bold")).pack(pady=5)

user_entry = tk.Entry(login_window,
                      bg="#e6f2ff",
                      font=("Arial", 12))
user_entry.pack(pady=5)

tk.Label(login_window, text="Password",
         bg="#f0f8ff", fg="#00008b",
         font=("Arial", 12, "bold")).pack(pady=5)

pass_entry = tk.Entry(login_window,
                      show="*",
                      bg="#e6f2ff",
                      font=("Arial", 12))
pass_entry.pack(pady=5)

tk.Button(login_window,
          text="Login",
          command=login,
          bg="#23b628",
          fg="white",
          font=("Arial", 12, "bold")).pack(pady=10)

login_error = tk.Label(login_window,
                       text="",
                       bg="#f0f8ff",
                       font=("Arial", 10, "bold"))
login_error.pack()

login_window.mainloop()