from requests import request

resp = request(url="https://uk.wikipedia.org/wiki/Fedora",method="Get")

print(resp.headers)