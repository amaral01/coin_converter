#Janela 500px 500px
#Titulo "Conversor de moedas" 
# Campos de Selecionar moedas Origem destino (Lista de valores) com labels
# Button Converter
# Lista de exibição com o nome das tabelas
import customtkinter
from pegar_moeda import nomes_moedas, conversoes_disponiveis 
from pegar_cotacao import pegar_cotacao_moeda

customtkinter.set_appearance_mode("dark")
customtkinter.set_default_color_theme("dark-blue")
janela = customtkinter.CTk()
janela.geometry("500x500")

dict_conversoes_disponiveis = conversoes_disponiveis()

titulo = customtkinter.CTkLabel(janela,text="Conversor de moedas", font=("",20))

texto_moeda_origem = customtkinter.CTkLabel(janela,text="Selecione a moeda de origem")

texto_moeda_destino = customtkinter.CTkLabel(janela,text="Selecione a moeda de destino")

def carregar_moeda_destino(moeda_selecionada):
    lista_moedas_destino = dict_conversoes_disponiveis[moeda_selecionada]
    campo_moeda_destino.configure(values= lista_moedas_destino)
    campo_moeda_destino.set(lista_moedas_destino[0])

def carregar_moeda_destino(moeda_selecionada):
    lista_moedas_destino = dict_conversoes_disponiveis[moeda_selecionada]

    campo_moeda_destino.configure(values= lista_moedas_destino)
    campo_moeda_destino.set(lista_moedas_destino[0])




campo_moeda_origem = customtkinter.CTkOptionMenu(janela,values=list(dict_conversoes_disponiveis.keys()),command=carregar_moeda_destino)
campo_moeda_destino = customtkinter.CTkOptionMenu(janela,values=["Selecione moeda de destino"])

def converter_moeda():
    moeda_origen = campo_moeda_origem.get()
    moeda_destino = campo_moeda_destino.get()

    if moeda_origen and moeda_destino:
        cotacao = pegar_cotacao_moeda(moeda_origen, moeda_destino)
        texto_cotacao_moeda.configure(text=f"1{moeda_origen} = {cotacao} {moeda_destino}")
    

botao_converter = customtkinter.CTkButton(janela,text="Converter", command=converter_moeda)

lista_moedas = customtkinter.CTkScrollableFrame(janela)

texto_cotacao_moeda = customtkinter.CTkLabel(janela,text="")


moedas_disponiveis = nomes_moedas()

for codigo_moeda in moedas_disponiveis:
    nome_moeda = moedas_disponiveis[codigo_moeda]
    texto_moeda =  customtkinter.CTkLabel(lista_moedas,text=f"{codigo_moeda}:{nome_moeda}")
    texto_moeda.pack()


titulo.pack(padx= 10,pady= 10)#ok

texto_moeda_origem.pack(padx= 10,pady= 10)#ok

campo_moeda_origem.pack(padx= 10)#ok

texto_moeda_destino.pack(padx= 10,pady= 10)

campo_moeda_destino.pack(padx= 10)

texto_cotacao_moeda.pack(padx= 10, pady = 10)

botao_converter.pack(padx= 10,pady= 10)

lista_moedas.pack(padx= 10,pady= 10)


#criar botoes textos e outros elementos
#Colocar todos os botoes
#Rodar Janela
janela.mainloop()