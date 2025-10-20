from currency_converter import CurrencyConverter
import tkinter as tk

c = CurrencyConverter()


print(c.convert(12, 'USD', 'INR'))

def convert_currency():
    try:
        amount = float(entry1.get())
        from_curr = entry2.get().upper()
        to_curr = entry3.get().upper()
        result = c.convert(amount, from_curr, to_curr)
        result_label.config(text=f"Converted Amount: {result:.2f} {to_curr}")
    except Exception as e:
        result_label.config(text="Error: Invalid input or currencies")

window = tk.Tk()
window.geometry("400x400")
window.title("Currency Converter")

label = tk.Label(window, text="Currency Converter", font=("Arial", 20))
label.pack()

label1 = tk.Label(window, text="Enter Amount:", font=("Arial", 15))
label1.place(x=70, y=100)
entry1 = tk.Entry(window)
entry1.place(x=270, y=105)

label2 = tk.Label(window, text="From Currency:", font=("Arial", 15))
label2.place(x=70, y=140)
entry2 = tk.Entry(window)
entry2.place(x=270, y=145)

label3 = tk.Label(window, text="To Currency:", font=("Arial", 15))
label3.place(x=70, y=180)
entry3 = tk.Entry(window)
entry3.place(x=270, y=185)

convert_button = tk.Button(window, text="Convert", command=convert_currency)
convert_button.place(x=150, y=220)

result_label = tk.Label(window, text="", font=("Arial", 15))
result_label.place(x=70, y=260)

window.mainloop()
