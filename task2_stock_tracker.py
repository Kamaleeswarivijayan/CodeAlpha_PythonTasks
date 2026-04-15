import tkinter as tk
from tkinter import ttk, messagebox
import csv

STOCKS = {
    "AAPL": 182.5,
    "TSLA": 248.0,
    "GOOGL": 175.3,
    "MSFT": 415.8,
    "AMZN": 186.4,
    "NVDA": 875.4
}

class StockApp:
    def __init__(self, root):
        self.root = root
        self.root.title("📊 Stock Portfolio Tracker")
        self.root.geometry("800x600")
        self.root.configure(bg="#eef2f7")

        self.portfolio = {}

        self.setup_ui()

    def setup_ui(self):

        # ---------------- TITLE ----------------
        title = tk.Label(self.root, text="📊 Stock Portfolio",
                         font=("Segoe UI", 22, "bold"),
                         bg="#eef2f7", fg="#2f3e46")
        title.pack(pady=15)

        # ---------------- CARD ----------------
        card = tk.Frame(self.root, bg="white", bd=0, highlightthickness=1,
                        highlightbackground="#dce3ea")
        card.pack(padx=40, pady=10, fill="both", expand=True)

        # ---------------- INPUT ----------------
        input_frame = tk.Frame(card, bg="white")
        input_frame.pack(pady=15)

        self.stock_var = tk.StringVar()
        self.qty_var = tk.StringVar()

        style = ttk.Style()
        style.theme_use("default")

        ttk.Combobox(input_frame,
                     textvariable=self.stock_var,
                     values=list(STOCKS.keys()),
                     width=12).grid(row=0, column=0, padx=8)

        tk.Entry(input_frame, textvariable=self.qty_var,
                 font=("Segoe UI", 10),
                 width=10, bd=1).grid(row=0, column=1, padx=8)

        tk.Button(input_frame, text="Add",
                  bg="#6b7c93", fg="white",
                  activebackground="#5a6c84",
                  relief="flat",
                  padx=12,
                  command=self.add_stock).grid(row=0, column=2, padx=8)

        # ---------------- TABLE ----------------
        table_frame = tk.Frame(card, bg="white")
        table_frame.pack(padx=20, pady=10, fill="both", expand=True)

        style.configure("Treeview",
                        font=("Segoe UI", 10),
                        rowheight=28,
                        background="white",
                        fieldbackground="white")

        style.configure("Treeview.Heading",
                        font=("Segoe UI", 11, "bold"),
                        background="#dce3ea")

        self.tree = ttk.Treeview(table_frame,
                                 columns=("Stock", "Qty", "Price", "Value"),
                                 show="headings")

        for col in ("Stock", "Qty", "Price", "Value"):
            self.tree.heading(col, text=col)
            self.tree.column(col, anchor="center")

        self.tree.pack(fill="both", expand=True)

        # ---------------- BUTTONS ----------------
        btn_frame = tk.Frame(card, bg="white")
        btn_frame.pack(pady=10)

        tk.Button(btn_frame, text="Delete",
                  bg="#c9a87b", fg="white",
                  relief="flat", padx=15,
                  command=self.delete_stock).pack(side="left", padx=10)

        tk.Button(btn_frame, text="Save CSV",
                  bg="#8ba88b", fg="white",
                  relief="flat", padx=15,
                  command=self.save_csv).pack(side="left", padx=10)

        # ---------------- TOTAL ----------------
        self.total_label = tk.Label(card,
                                   text="Total: $0",
                                   font=("Segoe UI", 14, "bold"),
                                   bg="white",
                                   fg="#2f3e46")
        self.total_label.pack(pady=10)

    # ---------------- LOGIC ----------------
    def add_stock(self):
        stock = self.stock_var.get()
        try:
            qty = float(self.qty_var.get())
        except:
            messagebox.showerror("Error", "Invalid quantity")
            return

        if stock not in STOCKS:
            messagebox.showerror("Error", "Select valid stock")
            return

        self.portfolio[stock] = self.portfolio.get(stock, 0) + qty
        self.update_table()

    def delete_stock(self):
        selected = self.tree.selection()
        if not selected:
            return

        stock = self.tree.item(selected[0])["values"][0]
        del self.portfolio[stock]
        self.update_table()

    def update_table(self):
        for i in self.tree.get_children():
            self.tree.delete(i)

        total = 0

        for stock, qty in self.portfolio.items():
            price = STOCKS[stock]
            value = price * qty
            total += value

            self.tree.insert("", "end",
                             values=(stock, qty, price, round(value, 2)))

        self.total_label.config(text=f"Total: ${round(total,2)}")

    def save_csv(self):
        with open("portfolio.csv", "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Stock", "Qty", "Price", "Value"])

            for stock, qty in self.portfolio.items():
                price = STOCKS[stock]
                writer.writerow([stock, qty, price, price*qty])

        messagebox.showinfo("Saved", "Portfolio saved as CSV!")

# RUN
root = tk.Tk()
app = StockApp(root)
root.mainloop()