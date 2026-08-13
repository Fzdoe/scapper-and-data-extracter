import requests
from bs4 import BeautifulSoup
import pandas as pd
url = "https://books.toscrape.com/"
response = requests.get(url)
response.raise_for_status()

soup = BeautifulSoup(response.text, "html.parser")

book_data = []
books = soup.find_all("article", class_="product_pod")
for book in books:
    title = book.find("h3").find("a")["title"]
    price = book.find("p", class_="price_color").text
    book_data.append({"Book Title": title, "Price": price})
    

df = pd.DataFrame(book_data)
df.to_csv("books_prices.csv", index=False)
print("Success: Live Ecommerce test completed. File saved")
