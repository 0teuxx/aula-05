import requests

import urllib, json
def apiDollar():

    # endereco
    url = 'https://economia.awesomeapi.com.br/json/last/USD-BRL'

    #requests vai pegar os dados np formato  json
    dados = requests.get(url, timeout =10).content 

    #vai transformar um dicionario em python
    cotacao = json.loads(dados)
    return cotacao['USDBRL']['ask']

#