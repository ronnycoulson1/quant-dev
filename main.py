from os import remove
import pandas as pd
import yfinance as yf
from fontTools.misc.cython import returns


##ONLY FOR FTCH
def fetch_func(ticker, period="max"):
    ticker = yf.Ticker(ticker)
    hist = ticker.history(period='max')
    hist = hist.reset_index()
    hist["Date"] = pd.to_datetime(hist["Date"])
    return hist


#CLEANING
def clean_data_func(ticker, period = "max"):

    df = fetch_func(ticker, period=period)
    columns = [
        "Date",
        "Open",
        "High",
        "Low",
        "Close",
        "Volume",
    ]
    return df[columns]



def get_data_func(ticker, year, period = "max"):
    data = clean_data_func(ticker, period=period)
    year_range = data[data["Date"].dt.year == year]
    return year_range





def average_close_func(ticker, year,  period = "max"):
    data = get_data_func(ticker, year, period=period)
    average_close = data["Close"].mean()

    return average_close


stock = average_close_func("MSFT", 2021)

print(f"Average close price for MSFT in is ${stock: .2f}")


