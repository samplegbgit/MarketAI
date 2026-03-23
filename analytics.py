import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

FILE = "market.csv"

def demand_trend():

    df = pd.read_csv(FILE)

    df["Day"] = range(1,len(df)+1)

    plt.plot(df["Day"],df["Demand"])

    plt.title("Demand Trend")
    plt.show()


def price_vs_demand():

    df = pd.read_csv(FILE)

    plt.scatter(df["Price"],df["Demand"])

    plt.xlabel("Price")
    plt.ylabel("Demand")
    plt.title("Price vs Demand")

    plt.show()


def predict_demand():

    df = pd.read_csv(FILE)

    if len(df) < 2:
        print("Not enough data")
        return

    X = df[["Price"]]
    y = df["Demand"]

    model = LinearRegression()
    model.fit(X,y)

    future_price = float(input("Enter future price: "))

    pred = model.predict([[future_price]])

    print("Predicted Demand:", round(pred[0],2))