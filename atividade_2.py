import requests
from bs4 import BeautifulSoup

url = "https://quotes.toscrape.com/"

response = requests.get(url, timeout=20)
soup = BeautifulSoup(response.text, "html.parser")

quotes = soup.find_all("div", class_="quote")

for q in quotes:
    texto = q.find("span", class_="text").get_text(strip=True)
    autor = q.find("small", class_="author").get_text(strip=True)

    print("Quote:", texto)
    print("Autor:", autor)
    print("-" * 40)