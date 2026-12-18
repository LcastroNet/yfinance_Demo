#writing data to csv
import yfinance as yf


ticker = "SPY"

df = yf.download(ticker, start="2000-01-01", end="2020-01-01");

df.to_csv(f"{ticker}_history.csv")

