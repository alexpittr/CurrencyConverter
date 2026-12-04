import customtkinter as ctk
import requests

ctk.set_appearance_mode("dark")     # "dark","light","system"
ctk.set_default_color_theme("green")  # "blue","green",""dark-blue"

window = ctk.CTk()

window.title("Currency Converter")
window.geometry("425x450")

API_KEY = "K3MQO5ISZGAYC6NI"
currencies = ["EUR", "USD", "GBP", "CAD", "INR", "CNY", "DKK"]

def get_rate(frm,to):
    url = ("https://www.alphavantage.co/query?function=CURRENCY_EXCHANGE_RATE"
           f"&from_currency={frm}&to_currency={to}&apikey={API_KEY}")
    print(url)
    data = requests.get(url).json()
    return float(data["Realtime Currency Exchange Rate"]["5. Exchange Rate"])

def convert():
    result = float(ent.get()) * get_rate(cb_from.get(), cb_to.get())
    lbl_result.configure(text=f"{result:.2f} {cb_to.get()}")

def swap():
    a, b = cb_from.get(), cb_to.get()
    cb_from.set(b)
    cb_to.set(a)


title = ctk.CTkLabel(window,text="$ Currency Converter 🤑",font=("Arial", 24, "bold"),corner_radius= 5, border_width=2,border_color="#38D151")
title.grid(row=0, column=0, columnspan=2, pady=15)

ctk.CTkLabel(window, text="Ποσό:").grid(row=1, column=0, padx=10, pady=8, sticky="e")
ent = ctk.CTkEntry(window, placeholder_text="enter sum of money ")
ent.grid(row=1, column=1, padx=10, pady=8)

ctk.CTkLabel(window, text="Από:").grid(row=2, column=0, padx=10, pady=8, sticky="e")
cb_from = ctk.CTkComboBox(window, values=currencies, state="readonly")
cb_from.set("EUR")
cb_from.grid(row=2, column=1, padx=10, pady=8)

ctk.CTkLabel(window, text="Σε:").grid(row=3, column=0, padx=10, pady=8, sticky="e")
cb_to = ctk.CTkComboBox(window, values=currencies, state="readonly")
cb_to.set("USD")
cb_to.grid(row=3, column=1, padx=10, pady=8)

btn = ctk.CTkButton(window, text="Convert(Enter)", command=convert)
btn.grid(row=4, column=1, pady=10)
window.bind("<Return>", lambda event: btn.invoke())

lbl_result = ctk.CTkLabel(window,text="",corner_radius= 5,font=("Arial", 24, "bold"), border_width=2,border_color="#38D151")
lbl_result.grid(row=5, column=0, columnspan=2, pady=5)

swap_button = ctk.CTkButton(window,text="↑↓",width=5,command=swap)
swap_button.place(x=275,y=135)

def theme(values):
    if values == "🌙":
        ctk.set_appearance_mode("dark")
    elif values == "☀":
        ctk.set_appearance_mode("light")



themebutton = ctk.CTkSegmentedButton(window,values=["☀","🌙"], command=theme,corner_radius=5, border_width=2, height=20,width=40)
themebutton.place(x=370,y=5)




window.mainloop()