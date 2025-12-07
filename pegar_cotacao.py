import requests  

                

def pegar_cotacao_moeda(argmoeda_origem, argmoeda_destino):

    
    link = f"https://economia.awesomeapi.com.br/json/last/{argmoeda_origem}-{argmoeda_destino}"
    

    requisicao  = requests.get(link)
    cotacao = requisicao.json()[f"{argmoeda_origem}{argmoeda_destino}"]["bid"]
    return cotacao



#status code
#200 -> deu certo a requisição
#300-> redirecionada
#400-> não consequiu fazer a requisicao
#500-> deu erro no sistema
