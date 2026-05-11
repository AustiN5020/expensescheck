import tkinter as tk

expenses = []

def add_expense():
    item = item_box.get()
    amount = amount_box.get()

    if item == "" or amount == "":
        info.config(text="Fill everything please")
        return

    try:
        amount = float(amount)
    except:
        info.config(text="Amount must be number")
        return

    expenses.append([item, amount])
    list_area.insert(tk.END, item + " - ₦" + str(amount))

    item_box.delete(0, tk.END)
    amount_box.delete(0, tk.END)
    info.config(text="Added!")

def show_total():
    total = 0
    for x in expenses:
        total = total + x[1]
    info.config(text="Total: ₦" + str(total))

def clear_all():
    expenses.clear()
    list_area.delete(0, tk.END)
    info.config(text="Cleared!")

app = tk.Tk()
app.title("My Expense Tracker")

item_text = tk.Label(app, text="Item")
item_text.pack()

item_box = tk.Entry(app)
item_box.pack()

amount_text = tk.Label(app, text="Amount")
amount_text.pack()

amount_box = tk.Entry(app)
amount_box.pack()

add_btn = tk.Button(app, text="Add", command=add_expense)
add_btn.pack()

total_btn = tk.Button(app, text="Show Total", command=show_total)
total_btn.pack()

clear_btn = tk.Button(app, text="Clear All", command=clear_all)
clear_btn.pack()

list_area = tk.Listbox(app, width=40)
list_area.pack()

info = tk.Label(app, text="")
info.pack()

app.mainloop()
