#Currency converter using yahoo finance API

import yfinance as yf

print(" ") #To create a space between the title and the first line of code
print("Base currency: EUR")
print("All available currencies: USD, GBP, JPY, AUD, CHF")
choose = input("Choose a currency to convert to: ")

if choose == "USD": #USD data
    data = yf.download("USDEUR=X", period="1d", interval="1d")
    amount = input("Enter amount in EUR: ")
    converted_amount = round(float(amount), 2) * data['Close'][0]
    print(str(amount) + " EUR is " + str(converted_amount) + " USD")

elif choose == "GBP": #GBP data
    data = yf.download("GBPEUR=X", period="1d", interval="1d")
    amount = input("Enter amount in EUR: ")
    converted_amount = round(float(amount), 2) * data['Close'][0]
    print(str(amount) + " EUR is " + str(converted_amount) + " GBP")

elif choose == "JPY": #JPY data
    data = yf.download("JPYEUR=X", period="1d", interval="1d")
    amount = input("Enter amount in EUR: ")
    converted_amount = round(float(amount), 2) * data['Close'][0]
    print(str(amount) + " EUR is " + str(converted_amount) + " JPY")

elif choose == "AUD": #AUD data
    data = yf.download("AUDEUR=X", period="1d", interval="1d")
    amount = input("Enter amount in EUR: ")
    converted_amount = round(float(amount), 2) * data['Close'][0]
    print(str(amount) + " EUR is " + str(converted_amount) + " AUD")

elif choose == "CHF": #CHF data
    data = yf.download("CHFEUR=X", period="1d", interval="1d")
    amount = input("Enter amount in EUR: ")
    converted_amount = round(float(amount), 2) * data['Close'][0]
    print(str(amount) + " EUR is " + str(converted_amount) + " CHF")

else:
    print("We don't have data on your currency. Please choose from the available currencies.")