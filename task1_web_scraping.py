
import requests
from bs4 import BeautifulSoup
import pandas as pd
from urllib.parse import urljoin
import time

url = "https://books.toscrape.com/"
book_data = []
page_count = 0

while url:
    response = requests.get(url, timeout=20)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    books = soup.find_all("article", class_="product_pod")

    for book in books:
        title = book.h3.a["title"]
        price = book.find("p", class_="price_color").text
        availability = book.find(
            "p", class_="instock availability"
        ).text.strip()

        rating_element = book.select_one("p.star-rating")
        rating = rating_element["class"][-1]

        book_data.append({
            "Title": title,
            "Price": price,
            "Availability": availability,
            "Rating": rating
        })

    page_count += 1
    print("Pages completed:", page_count)

    next_page = soup.select_one("li.next a")

    if next_page:
        url = urljoin(url, next_page["href"])
        time.sleep(0.2)
    else:
        url = None

df = pd.DataFrame(book_data)

df.to_csv("books_dataset.csv", index=False, encoding="utf-8-sig")

print("\nTotal pages:", page_count)
print("Total books:", len(df))
print("Dataset saved successfully!")
print(df.head())
