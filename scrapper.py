from requests import request
from bs4 import BeautifulSoup
from pydantic import HttpUrl

def find_in_all_page_title_price(url:HttpUrl) -> dict:
    names = []
    prices = []
    headers = []
    
    req = request(method="get", url=url)
    
    all_page = BeautifulSoup(markup=req.text,features="html.parser")
    for i in all_page.find_all('h3'):
        headers.append(i)

    # it's for parsing returned elemets from original page
    headers_page = BeautifulSoup(str(headers),'html.parser')

    for i in headers_page.find_all("a"):
        names.append(i.get("title"))


    for i in all_page.find_all('p',class_ = "price_color"):
        prices.append(i.text)

    name_prices = zip(names,prices)
    return dict(name_prices)

#print(find_in_all_page_title_price("https://books.toscrape.com/catalogue/page-1.html"))


