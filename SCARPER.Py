import requests
from bs4 import BeautifulSoup
import pandas as pd

base_url = "http://books.toscrape.com/catalogue/page-{}.html"

titles = []
prices = []
ratings = []

# Scrape first 5 pages (you can increase)
for page in range(1, 6):
    url = base_url.format(page)
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    books = soup.find_all("article", class_="product_pod")

    for book in books:
        # Title
        title = book.h3.a["title"]
        titles.append(title)

        # Price
        price = book.find("p", class_="price_color").text
        prices.append(price)

        # Rating
        rating = book.find("p", class_="star-rating")["class"][1]
        ratings.append(rating)

    print(f"Page {page} scraped successfully")

# Create DataFrame
df = pd.DataFrame({
    "Title": titles,
    "Price": prices,
    "Rating": ratings
})

# Save to CSV
df.to_csv("books_data.csv", index=False)

print("\nScraping Completed. Data saved as books_data.csv")