import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://quotes.toscrape.com/"
response = requests.get(url, timeout=15)

print("Status Code:", response.status_code)

soup = BeautifulSoup(response.text, "html.parser")

print("Website Title:", soup.title.text)

quotes = soup.find_all("span", class_="text")
authors = soup.find_all("small", class_="author")

data = []

for quote, author in zip(quotes, authors):
    data.append({
        "Quote": quote.text,
        "Author": author.text
    })

df = pd.DataFrame(data)

print("\nExtracted Dataset:")
print(df.to_string(index=False))

df.to_csv("quotes_dataset.csv", index=False)

print("\nDataset created successfully!")