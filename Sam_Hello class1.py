#
# Sam, 2026/2/25
# Sam_Hello.py
# Print Hello
#

name = "THU"
price = 250
units_sold = 2500

total_sales = price * units_sold
print("Hello",)
print("How are you?")

quarterly_profit = 85_000

if quarterly_profit > 100_000:
    print("Outstanding quarter — bonus approved.")
elif quarterly_profit > 50_000:
    print("Good quarter — on target.")
elif quarterly_profit > 0:
    print("Marginal quarter — review costs.")
else:
    print("Loss this quarter — action required.")
