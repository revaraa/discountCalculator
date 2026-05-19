import tkinter as tk
from tkinter import messagebox


#main window
app = tk.Tk()
app.title("Shopping Discount App")
app.geometry("500x500")
app.configure(bg="#f5f5f5")
app.resizable(False, False)


#title
title_label = tk.Label(
    app,
    text="Discount Price Calculator",
    font=("Helvetica", 16, "bold"),
    bg="#f5f5f5",
    fg="#333333",
)
title_label.pack(pady=15)


#original price
price_text = tk.Label(
    app,
    text="Enter Original Price",
    font=("Helvetica", 11),
    bg="#f5f5f5",
)
price_text.pack(anchor="w", padx=30)

price_input = tk.Entry(app, width=25, font=("Helvetica", 11))
price_input.pack(pady=8)


#discount
discount_text = tk.Label(
    app,
    text="Enter Discount (%)",
    font=("Helvetica", 11),
    bg="#f5f5f5",
)
discount_text.pack(anchor="w", padx=30)

discount_input = tk.Entry(app, width=25, font=("Helvetica", 11))
discount_input.pack(pady=8)


#quantity
qty_text = tk.Label(
    app,
    text="Enter Quantity",
    font=("Helvetica", 11),
    bg="#f5f5f5",
)
qty_text.pack(anchor="w", padx=30)

qty_input = tk.Entry(app, width=25, font=("Helvetica", 11))
qty_input.pack(pady=8)


#function
def process_total():
    try:
        #get input values
        item_price = float(price_input.get())
        discount_value = float(discount_input.get())
        total_item = int(qty_input.get())

        #validation
        if item_price < 0 or discount_value < 0 or total_item <= 0:
            messagebox.showwarning(
                "Invalid Input",
                "Please enter positive numbers only!"
            )
            return

        if discount_value > 100:
            messagebox.showwarning(
                "Invalid Discount",
                "Discount cannot be more than 100%!"
            )
            return

        #calculation
        price_after_discount = item_price - (
            item_price * discount_value / 100
        )

        grand_total = price_after_discount * total_item

        #update result
        result_label.config(
            text=f"Total Payment: Rp {grand_total:,.0f}"
        )

    except ValueError:
        messagebox.showerror(
            "Input Error",
            "Please fill all fields with numbers!"
        )


#button
calculate_btn = tk.Button(
    app,
    text="Count Total",
    font=("Helvetica", 11, "bold"),
    bg="#2196F3",
    fg="white",
    width=18,
    relief="flat",
    command=process_total,
)
calculate_btn.pack(pady=20)


#result
result_label = tk.Label(
    app,
    text="Total Payment: Rp 0",
    font=("Helvetica", 13, "bold"),
    bg="#f5f5f5",
    fg="#008000",
)
result_label.pack(pady=10)


#run app
app.mainloop()