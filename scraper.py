import os
import time
from datetime import date
from urllib.parse import urljoin

import pandas as pd
import requests
from bs4 import BeautifulSoup

START_URL = "https://books.toscrape.com/"
HEADERS = {"User-Agent": "Mozilla/5.0 (portfolio project)"}


def scrape_page(page_url):
    """Return the books on one page and the URL of the next page."""
    response = requests.get(page_url, headers=HEADERS, timeout=10)
    response.encoding = "utf-8"
    soup = BeautifulSoup(response.text, "html.parser")

    page_books = []
    for book in soup.find_all("article", class_="product_pod"):
        a_tag = book.find("h3").find("a")
        page_books.append({
            "title": a_tag["title"],
            "price": book.find("p", class_="price_color").text,
            "stock": book.find("p", class_="instock").get_text(strip=True),
            "rating": book.find("p", class_="star-rating")["class"][1],
            "link": urljoin(page_url, a_tag["href"]),
        })

    next_tag = soup.find("li", class_="next")
    next_url = urljoin(page_url, next_tag.find("a")["href"]) if next_tag else None
    return page_books, next_url


# ---------- 1. Visit all pages ----------
all_books = []
url = START_URL
page = 1

while url:
    books, url = scrape_page(url)
    all_books.extend(books)
    print(f"Page {page}: {len(books)} books (total {len(all_books)})")
    page += 1
    time.sleep(1)  # be polite: wait 1 second between pages

print("\nDone! Total books:", len(all_books))

# ---------- 2. Clean with pandas ----------
df = pd.DataFrame(all_books)

df["price"] = df["price"].str.replace("£", "", regex=False).astype(float)

rating_map = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}
df["rating"] = df["rating"].map(rating_map)

df["in_stock"] = df["stock"].str.contains("In stock")
df = df.drop(columns=["stock"])

today = date.today().isoformat()
df["scraped_at"] = today

# ---------- 3. Save ----------
os.makedirs("data", exist_ok=True)
csv_path = f"data/books_{today}.csv"
df.to_csv(csv_path, index=False)
df.to_excel(f"data/books_{today}.xlsx", index=False)

print("\nSaved:", csv_path)
print(df.head())
print("\nAverage price: £", round(df["price"].mean(), 2))
print("Rating distribution:")
print(df["rating"].value_counts().sort_index())
