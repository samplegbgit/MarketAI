from data_manager import add_data
from analytics import demand_trend, price_vs_demand, predict_demand

while True:

    print("\n MarketAI")

    print("1 Add Market Data")
    print("2 Show Demand Trend")
    print("3 Price vs Demand")
    print("4 Predict Demand")
    print("5 Exit")

    choice = input("Choose: ")

    if choice == "1":

        product = input("Product: ")
        price = float(input("Price: "))
        demand = float(input("Demand: "))

        add_data(product,price,demand)

    elif choice == "2":

        demand_trend()

    elif choice == "3":

        price_vs_demand()

    elif choice == "4":

        predict_demand()

    elif choice == "5":

        break