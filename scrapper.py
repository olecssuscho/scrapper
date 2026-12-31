from requests import request
from bs4 import BeautifulSoup

resp = request(method="get",url="https://books.toscrape.com/catalogue/page-1.html")

all_page = BeautifulSoup(resp.text,"html.parser")

name_prices = {}
names = []
prices = []
headers = []

for i in all_page.find_all('h3'):
    headers.append(i)

# it's for parsing returned elemets from original page
headers_page = BeautifulSoup(str(headers),'html.parser')

for i in headers_page.find_all("a"):
    names.append(i.get("title"))


for i in all_page.find_all('p',class_ = "price_color"):
    prices.append(i.text)

name_prices = zip(names,prices)
for i in name_prices:
   print(i)
