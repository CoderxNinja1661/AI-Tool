import tkinter as tk
from tkinter import ttk, messagebox
from collections import deque

class Product:
    def __init__(self, pid, name, price, stock):
        self.pid = int(pid)
        self.name = name
        self.price = float(price)
        self.stock = int(stock)

class ProductManager:
    def __init__(self):
        self.products = []
        self.map = {}
        self.graph = {}

    def add(self, p):
        if p.pid in self.map:
            return False
        self.products.append(p)
        self.map[p.pid] = p
        self.graph[p.pid] = []
        return True

    def delete(self, pid):
        if pid in self.map:
            self.products.remove(self.map[pid])
            del self.map[pid]
            del self.graph[pid]
            for k in self.graph:
                if pid in self.graph[k]:
                    self.graph[k].remove(pid)
            return True
        return False

    def update(self, pid, name, price, stock):
        if pid in self.map:
            p = self.map[pid]
            p.name = name
            p.price = float(price)
            p.stock = int(stock)
            return True
        return False

    def linear_search(self, name):
        for p in self.products:
            if p.name.lower() == name.lower():
                return p
        return None

    def binary_search(self, pid):
        self.products.sort(key=lambda x: x.pid)
        low, high = 0, len(self.products)-1
        while low <= high:
            mid = (low+high)//2
            if self.products[mid].pid == pid:
                return self.products[mid]
            elif self.products[mid].pid < pid:
                low = mid+1
            else:
                high = mid-1
        return None

    def sort_price(self):
        self.products.sort(key=lambda x: x.price)

    def greedy_restock(self):
        return sorted(self.products, key=lambda x: x.stock)[:3]

    def total_value(self):
        return sum(p.price * p.stock for p in self.products)

    def connect(self, pid1, pid2):
        if pid1 in self.graph and pid2 in self.graph:
            if pid2 not in self.graph[pid1]:
                self.graph[pid1].append(pid2)
            if pid1 not in self.graph[pid2]:
                self.graph[pid2].append(pid1)

    def bfs(self, start):
        if start not in self.graph:
            return []
        visited = set([start])
        queue = deque([start])
        result = []
        while queue:
            node = queue.popleft()
            result.append(self.map[node].name)
            for neighbor in self.graph[node]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)
        return result

    def dfs(self, start):
        if start not in self.graph:
            return []
        visited = set()
        result = []
        def dfs_util(node):
            visited.add(node)
            result.append(self.map[node].name)
            for neighbor in self.graph[node]:
                if neighbor not in visited:
                    dfs_util(neighbor)
        dfs_util(start)
        return result

pm = ProductManager()

root = tk.Tk()
root.title("Advanced Product Management System")
root.geometry("900x600")

cols = ("ID", "Name", "Price", "Stock")
tree = ttk.Treeview(root, columns=cols, show="headings")

for col in cols:
    tree.heading(col, text=col)

tree.pack(fill="both", expand=True)

def refresh():
    tree.delete(*tree.get_children())
    for p in pm.products:
        tag = "low" if p.stock < 3 else ""
        tree.insert("", tk.END, values=(p.pid, p.name, p.price, p.stock), tags=(tag,))
    tree.tag_configure("low", background="red")

def add_product():
    try:
        p = Product(id_entry.get(), name_entry.get(), price_entry.get(), stock_entry.get())
        if pm.add(p):
            refresh()
        else:
            messagebox.showerror("Error", "Duplicate ID")
    except:
        messagebox.showerror("Error", "Invalid input")

def delete_product():
    try:
        pid = int(id_entry.get())
        if pm.delete(pid):
            refresh()
        else:
            messagebox.showerror("Error", "Not found")
    except:
        messagebox.showerror("Error", "Enter valid ID")

def update_product():
    try:
        pid = int(id_entry.get())
        if pm.update(pid, name_entry.get(), price_entry.get(), stock_entry.get()):
            refresh()
        else:
            messagebox.showerror("Error", "Not found")
    except:
        messagebox.showerror("Error", "Invalid input")

def search_name():
    result = pm.linear_search(name_entry.get())
    if result:
        messagebox.showinfo("Found", f"{result.name} ₹{result.price}")
    else:
        messagebox.showerror("Not Found", "No product")

def search_id():
    try:
        pid = int(id_entry.get())
        result = pm.binary_search(pid)
        if result:
            messagebox.showinfo("Found", result.name)
        else:
            messagebox.showerror("Not Found", "No product")
    except:
        messagebox.showerror("Error", "Invalid ID")

def sort_products():
    pm.sort_price()
    refresh()

def restock():
    items = pm.greedy_restock()
    msg = "\n".join([f"{p.name} (Stock {p.stock})" for p in items])
    messagebox.showinfo("Restock", msg)

def total():
    messagebox.showinfo("Total Value", f"₹ {pm.total_value()}")

def connect_products():
    try:
        pid1 = int(id_entry.get())
        pid2 = int(stock_entry.get())
        if pid1 == pid2:
            messagebox.showerror("Error", "Cannot connect same node")
            return
        if pid1 not in pm.map or pid2 not in pm.map:
            messagebox.showerror("Error", "Product ID not found")
            return
        pm.connect(pid1, pid2)
        messagebox.showinfo("Connected", f"{pid1} <-> {pid2}")
    except:
        messagebox.showerror("Error", "Invalid IDs")

def run_bfs():
    try:
        pid = int(id_entry.get())
        if pid not in pm.map:
            messagebox.showerror("Error", "Start node not found")
            return
        result = pm.bfs(pid)
        messagebox.showinfo("BFS Traversal", " -> ".join(result))
    except:
        messagebox.showerror("Error", "Invalid input")

def run_dfs():
    try:
        pid = int(id_entry.get())
        if pid not in pm.map:
            messagebox.showerror("Error", "Start node not found")
            return
        result = pm.dfs(pid)
        messagebox.showinfo("DFS Traversal", " -> ".join(result))
    except:
        messagebox.showerror("Error", "Invalid input")

frame = tk.Frame(root)
frame.pack(pady=10)

tk.Label(frame, text="ID").grid(row=0, column=0)
id_entry = tk.Entry(frame)
id_entry.grid(row=0, column=1)

tk.Label(frame, text="Name").grid(row=0, column=2)
name_entry = tk.Entry(frame)
name_entry.grid(row=0, column=3)

tk.Label(frame, text="Price").grid(row=1, column=0)
price_entry = tk.Entry(frame)
price_entry.grid(row=1, column=1)

tk.Label(frame, text="Stock").grid(row=1, column=2)
stock_entry = tk.Entry(frame)
stock_entry.grid(row=1, column=3)

btn = tk.Frame(root)
btn.pack(pady=10)

tk.Button(btn, text="Add", command=add_product).grid(row=0, column=0, padx=5)
tk.Button(btn, text="Update", command=update_product).grid(row=0, column=1, padx=5)
tk.Button(btn, text="Delete", command=delete_product).grid(row=0, column=2, padx=5)
tk.Button(btn, text="Search Name", command=search_name).grid(row=0, column=3, padx=5)
tk.Button(btn, text="Search ID", command=search_id).grid(row=0, column=4, padx=5)
tk.Button(btn, text="Sort Price", command=sort_products).grid(row=0, column=5, padx=5)
tk.Button(btn, text="Restock", command=restock).grid(row=0, column=6, padx=5)
tk.Button(btn, text="Total Value", command=total).grid(row=0, column=7, padx=5)

tk.Button(btn, text="Connect", command=connect_products).grid(row=1, column=0, padx=5)
tk.Button(btn, text="BFS", command=run_bfs).grid(row=1, column=1, padx=5)
tk.Button(btn, text="DFS", command=run_dfs).grid(row=1, column=2, padx=5)

root.mainloop()
