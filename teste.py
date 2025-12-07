import requests
#link  = "http://economia.awesomeapi.com.br/'last/USD-BRL"
link = "https://economia.awesomeapi.com.br/json/last/USD-BRL"
requisicao = requests.get(link)

print(requisicao.json())