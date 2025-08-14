import requests
import pandas as pd
import matplotlib.pyplot as plt
url = "https://api.coingecko.com/api/v3/coins/bitcoin/market_chart?vs_currency=usd&days=1"
response = requests.get(url)
data = response.json()
prices = data['prices']
df = pd.DataFrame(prices, columns=['timestamp', 'price'])
df['timestamp'] = pd.to_datetime(df['timestamp'], unit='ms')
plt.figure(figsize=(10, 5))
plt.plot(df['timestamp'], df['price'], label='Bitcoin Price (USD)')
plt.xlabel("Time")
plt.ylabel("Price (USD)")
plt.title("Bitcoin Price in Last 24 Hours")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()


