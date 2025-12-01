import tkinter as tk

root = tk.Tk()
root.title("Payment")
root.geometry("400x400")

# create the payment form
payment_form = tk.Frame(root, bg='#F0F0F0', pady=20, padx=10)
payment_form.pack(fill=tk.BOTH, expand=True)

# create the amount label and entry
amount_label = tk.Label(payment_form, text="Amount:", font=("Arial", 14), bg='#F0F0F0')
amount_label.grid(row=0, column=0, padx=10, pady=10, sticky='w')
amount_entry = tk.Entry(payment_form, font=("Arial", 14))
amount_entry.grid(row=0, column=1, pady=10)

# create the currency label and entry
currency_label = tk.Label(payment_form, text="Currency:", font=("Arial", 14), bg='#F0F0F0')
currency_label.grid(row=1, column=0, padx=10, pady=10, sticky='w')
currency_entry = tk.Entry(payment_form, font=("Arial", 14))
currency_entry.grid(row=1, column=1, pady=10)

# create the card number label and entry
card_number_label = tk.Label(payment_form, text="Card Number:", font=("Arial", 14), bg='#F0F0F0')
card_number_label.grid(row=2, column=0, padx=10, pady=10, sticky='w')
card_number_entry = tk.Entry(payment_form, font=("Arial", 14))
card_number_entry.grid(row=2, column=1, pady=10)

# create the expiration date label and entry
exp_date_label = tk.Label(payment_form, text="Expiration Date:", font=("Arial", 14), bg='#F0F0F0')
exp_date_label.grid(row=3, column=0, padx=10, pady=10, sticky='w')
exp_month_entry = tk.Entry(payment_form, font=("Arial", 14), width=2)
exp_month_entry.grid(row=3, column=1, pady=10, sticky='w')
exp_year_entry = tk.Entry(payment_form, font=("Arial", 14), width=4)
exp_year_entry.grid(row=3, column=1, pady=10, padx=10, sticky='e')

# create the cvc label and entry
cvc_label = tk.Label(payment_form, text="CVC:", font=("Arial", 14), bg='#F0F0F0')
cvc_label.grid(row=4, column=0, padx=10, pady=10, sticky='w')
cvc_entry = tk.Entry(payment_form, font=("Arial", 14), width=3)
cvc_entry.grid(row=4, column=1, pady=10)

# create the submit button
submit_button = tk.Button(root, text="Submit", font=("Arial", 14), bg='#4CAF50', fg='#FFF', padx=20, pady=10, bd=0)
submit_button.pack(pady=20)

root.mainloop()

