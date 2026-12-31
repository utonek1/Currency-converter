#Currency converter using yahoo finance API

import yfinance as yf

print(" ") #To create a space between the title and the first line of code
print("Base currency: EUR")
print("All available currencies: USD, GBP, JPY, AUD, CHF")
choose = input("Choose a currency to convert to: ")
print(" ") #To create a space

if choose == "USD": #USD data
    data = yf.download("EURUSD=X", period="1d", interval="1d")
    rate = data['Close'].dropna().iloc[-1].item()
    amount = input("Enter amount in EUR: ")
    converted_amount = round(float(amount) * rate, 2)
    print(" ") #To create a space
    print(str(amount) + " EUR is " + str(converted_amount) + " USD")
    print(" ") #To create a space

elif choose == "GBP": #GBP data
    data = yf.download("EURGBP=X", period="1d", interval="1d")
    rate = data['Close'].dropna().iloc[-1].item()
    amount = input("Enter amount in EUR: ")
    converted_amount = round(float(amount) * rate, 2)
    print(" ") #To create a space
    print(str(amount) + " EUR is " + str(converted_amount) + " GBP")
    print(" ") #To create a space

elif choose == "JPY": #JPY data
    data = yf.download("EURJPY=X", period="1d", interval="1d")
    rate = data['Close'].dropna().iloc[-1].item()
    amount = input("Enter amount in EUR: ")
    converted_amount = round(float(amount) * rate, 2)
    print(" ") #To create a space
    print(str(amount) + " EUR is " + str(converted_amount) + " JPY")
    print(" ") #To create a space

elif choose == "AUD": #AUD data
    data = yf.download("EURAUD=X", period="1d", interval="1d")
    rate = data['Close'].dropna().iloc[-1].item()
    amount = input("Enter amount in EUR: ")
    converted_amount = round(float(amount) * rate, 2)
    print(" ") #To create a space
    print(str(amount) + " EUR is " + str(converted_amount) + " AUD")
    print(" ") #To create a space

elif choose == "CHF": #CHF data
    data = yf.download("EURCHF=X", period="1d", interval="1d")
    rate = data['Close'].dropna().iloc[-1].item()
    amount = input("Enter amount in EUR: ")
    converted_amount = round(float(amount) * rate, 2)
    print(" ") #To create a space
    print(str(amount) + " EUR is " + str(converted_amount) + " CHF")
    print(" ") #To create a space

else:
    print("We don't have data on your currency. Please choose from the available currencies.")
    print(" ") #To create a space