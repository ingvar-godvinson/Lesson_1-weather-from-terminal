import requests


url_template = "https://wttr.in/{}?nTqm&lang=ru"
cities = [
    url_template.format("london"),
    url_template.format("svo"),
    url_template.format("череповец"),
]

for url_template in cities:
    response = requests.get(url_template)
    response.raise_for_status()
    print(response.text)
