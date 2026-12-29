from requests import request
from bs4 import BeautifulSoup


resp = request(url="https://uk.wikipedia.org/wiki/Fedora",method="POST",
headers={"User-Agent":"Mozilla/5.0 (X11; Linux x86_64; rv:162.0) Gecko/20100101 Firefox/162.0"},
cookies = {"Cookie":"GeoIP=UA:53:Hlobyne:49.39:33.26:v4; WMF-Uniq=1_RP-gZ3S0sBhXBGVbe7zgRFAAEBAFvd4MRz3x05sU_NaTc2LwEIfE548R_8B2fA"})

print(f"Response headers: {resp.headers}")
print(f"Status code: {resp.status_code}")
print(f"Text: {resp.text}")
print(f"Json: {resp.json}")