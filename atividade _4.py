import requests
from bs4 import BeautifulSoup

url = "https://realpython.github.io/fake-jobs/"

response = requests.get(url, timeout=20)
soup = BeautifulSoup(response.text, "html.parser")

jobs = soup.find_all("div", class_="card-content")

for job in jobs:
    titulo = job.find("h2", class_="title").text.strip()
    empresa = job.find("h3", class_="company").text.strip()
    local = job.find("p", class_="location").text.strip()

    print("Cargo:", titulo)
    print("Empresa:", empresa)
    print("Local:", local)
    print("-" * 40)