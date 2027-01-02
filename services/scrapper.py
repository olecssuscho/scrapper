from requests import request
from bs4 import BeautifulSoup


def find_in_all_page_title_price(url: str) -> dict:
    names = []
    prices = []
    headers = []

    req = request(method="get", url=url, timeout=10)

    req.encoding = "utf-8"

    all_page = BeautifulSoup(markup=req.text, features="html.parser")
    for i in all_page.find_all("h3"):
        headers.append(i)

    # it's for parsing returned elemets from original page
    headers_page = BeautifulSoup(str(headers), "html.parser")

    for i in headers_page.find_all("a"):
        names.append(i.get("title"))

    for i in all_page.find_all("p", class_="price_color"):
        prices.append(i.text)

    name_prices = zip(names, prices)
    result = []
    for name, price in name_prices:
        result.append({"name":name,"price":price})
    return result
