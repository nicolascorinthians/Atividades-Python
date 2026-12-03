import tkinter as tk
from tkinter import messagebox

janela = tk.Tk()
janela.geometry("720x400")
janela.title("Contador de Cliques")

clique = 0

def zerar():
    global zerar
    global clique
    clique = 0
    contador.config(text=clique)
    
    if clique == 0:
        contador.config(fg="black")

def acrescentar():
    global clique
    clique += 1
    contador.config(text=clique)

    if clique == 10:
        messagebox.showinfo(title="Parabéns!!", message="Você chegou em 10 cliques.\nAgora você pode zerar o contador.")
        contador.config(fg="red")
        tk.Button(janela, text="Zerar", font=("Arial", 15, "bold"), bg="lightgrey", command=zerar).place(x=251, y=236)

def menos1():
    global clique
    clique -= 1
    contador.config(text=clique)
    
    if clique < 0:
        clique = 0
        messagebox.showerror(title="Aviso!!!", message="Não é permitido número abaixo de zero.")
        contador.config(text=0)
    elif clique < 10:
        contador.config(fg="black")

tk.Label(janela,text="Contador de Cliques", font=("Arial", 40, "bold")).pack(pady=50)
contador = tk.Label(janela, text="0", font=("Arial", 40, "bold"))
contador.pack()

botao = tk.Button(janela, text="Clique",font=("Arial", 15, "bold"), bg="lightgrey", command=acrescentar)
botao.pack()
tk.Button(janela, text="-1",font=("Arial", 15, "bold"), bg="lightgrey", command=menos1).place(x=400, y=236)

janela.resizable(False,False)
janela.mainloop()