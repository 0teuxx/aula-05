# Uso do tkinter

import tkinter as tk
from moedas import apiDollar
#
def dolar():
    cotacao = float(apiDollar())
    reais = float(valor.get())
    conta = round(reais / cotacao, 2)
    mensagem = f'Com R$ {reais} reais comprase $ {conta} dolares'
    resposta.config(text=mensagem)
    #return mensagem
janela = tk.Tk()

janela.geometry("400x500")
janela.title("aula 04 - tkinter")
janela.configure(bg ='#024554')
titulo = tk.Label(janela, text= 'conversor de reais para dolar', font=('verdana', 12), fg= '#024554', bg = '#A8B545')
titulo.pack(pady=10)

rotulo = tk.Label(janela, text= 'digite o valor em reais para converter', font=('verdana', 12), fg= '#024554', bg = '#A8B545')
rotulo.pack(pady=10)


valor = tk.Entry(janela, bg='#024554', fg='#A8B545')
valor.pack(pady=10)

botao = tk.Button(janela, text='coverter',command= dolar,  bg='#024554', fg='#A8B545' )
botao.pack(pady=10)

resposta = tk.Label(janela, text= '', font=('verdana', 12), fg= '#024554', bg = '#A8B545')
resposta.pack(pady=10)
resposta.pack(padx= 3)
janela.mainloop()
