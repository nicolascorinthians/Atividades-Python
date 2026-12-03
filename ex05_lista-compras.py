import tkinter as tk
from tkinter import messagebox

# Criação da janela
janela = tk.Tk()
janela.title("Lista de Compras")
janela.geometry("570x350")

# Função para adicionar os itens digitados na lista e não deixar itens repetidos
def add_item():
    
    item_digitado = item.get()
    
    if item_digitado == "":
        messagebox.showwarning("Aviso", "Tem que primeiro digitar o item")
        return

    itens_atuais = lista.get(0, tk.END)

    if item_digitado.lower() in [i.lower() for i in itens_atuais]:
        messagebox.showwarning("Aviso", f"O item '{item_digitado}' já está na lista!")
        return
    
    lista.insert(tk.END, item_digitado)
    item.delete(0, tk.END)
    atualizar_total()

# Função para limpar a lsita
def limpar_lista():
    
    pergunta = messagebox.askyesno("Aviso", "Deseja apagar todos os itens da lista")

    if pergunta == True:
        lista.delete(0, tk.END)
        atualizar_total()

# Função para remover o item selecionado
def remover_selecionado():

    selecionado = lista.curselection()

    if selecionado:
       lista.delete(selecionado)
       atualizar_total()
    
    else:
        messagebox.showinfo("Aviso", "Selecione um item para remover")

# Função para atualizar o contador de itens
def atualizar_total():
    quantidade = lista.size()
    
    contador.config(text=str(quantidade))

# Texto "Lista de Compras"
tk.Label(janela, text="Lista de Compras", font=("Arial", 25, "bold")).pack()

# Texto "Itens para adicionar"
tk.Label(janela, text="Itens para adicionar: ", font=("Arial", 18)).place(x=20, y=70)

# Campo para adicionar os itens
item = tk.Entry(janela, font=("Arial", 15))
item.place(x=20, y=100)

# Botão para adicionar os itens
tk.Button(janela, text="Adicionar", font=("Arial", 13), command=add_item).place(x=20, y=135)

# Botão para limpar a lista
tk.Button(janela, text="Limpar lista", font=("Arial", 13), command=limpar_lista).place(x=130, y=135)

# Botão para remover o item selecionado
tk.Button(janela,text="Remover selecionado", font=("Arial", 13), command=remover_selecionado).place(x=39, y=175)

# Texto "Itens Adicionados"
tk.Label(janela, text="Itens Adicionados:", font=("Arial", 15)).place(x=360, y=72)

# Contador de Itens
contador = tk.Label(janela, text="0", font=("Arial", 15))
contador.place(x=525, y=73)

# Lista dos itens
lista = tk.Listbox(janela, font=("Arial", 15))
lista.place(x=340, y=100)


janela.resizable(False, False)
janela.mainloop()