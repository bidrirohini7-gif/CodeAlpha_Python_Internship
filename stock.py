stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 2700,
    "MSFT": 320
}

total = 0

n = int(input("How many stocks you want to enter: "))

for i in range(n):
    name = input("Enter stock name: ").upper()
    qty = int(input("Enter quantity: "))

    if name in stocks:
        value = stocks[name] * qty
        total += value
        print("Value of", name, "=", value)
    else:
        print("Stock not found")

print("Total Investment Value:", total)