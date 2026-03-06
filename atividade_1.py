import requests
from bs4 import BeautifulSoup

url = "https://github.com/trending"

response = requests.get(url, timeout=20)

soup = BeautifulSoup(response.text, "html.parser")

repos = soup.find_all("article", class_="Box-row")

for repo in repos:
    
    titulo = repo.h2.a.get_text(strip=True).replace("\n", "").replace(" ", "")
    
    
    desc_tag = repo.find("p")
    descricao = desc_tag.get_text(strip=True) if desc_tag else "Sem descrição"
    
    
    lang_tag = repo.find("span", itemprop="programmingLanguage")
    linguagem = lang_tag.get_text(strip=True) if lang_tag else "N/A"
    
    
    stars_tag = repo.find("a", href=lambda x: x and "stargazers" in x)
    stars = stars_tag.get_text(strip=True) if stars_tag else "0"
    
    print(f"Repo: {titulo}")
    print(f"Descrição: {descricao}")
    print(f"Linguagem: {linguagem}")
    print(f"Stars: {stars}")
    print("-" * 40)