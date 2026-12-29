from requests import request
from bs4 import BeautifulSoup
from config import settings

resp = request(url="https://uk.wikipedia.org/wiki/Fedora",method="POST",
headers={"User-Agent":"Mozilla/5.0 (X11; Linux x86_64; rv:162.0) Gecko/20100101 Firefox/162.0"},
cookies = settings.cookies)

print(f"Response headers: {resp.headers}")
print(f"Status code: {resp.status_code}")
print(f"Json: {resp.json}")

bf = BeautifulSoup(markup=resp.text,features="html.parser")


for i in bf.find_all("span",class_ = "mw-page-title-main"):
    print(i.text)

