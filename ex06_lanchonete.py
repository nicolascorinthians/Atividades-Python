import tkinter as tk
from tkinter import messagebox

# Criação da janela
janela = tk.Tk()
janela.title("Pedido de Lanchonete")
janela.geometry("450x420")

# Variáveis BooleanVar para cada item
hamburguer = tk.BooleanVar()
batata = tk.BooleanVar()
refrigerante = tk.BooleanVar()
suco = tk.BooleanVar()
gorjeta = tk.BooleanVar()

# Função para calcular o total
def calcular_total():
    total = 0

    if hamburguer.get():
        total += 18
    if batata.get():
        total += 10
    if refrigerante.get():
        total += 6
    if suco.get():
        total += 7

    # Verifica se nenhum item foi marcado
    if total == 0:
        messagebox.showwarning("Aviso", "Selecione pelo menos um item do cardápio!")
        return

    # Aplica gorjeta de 10%
    if gorjeta.get():
        total = total * 1.10

    # Formata o total com vírgula
    total_formatado = f"{total:.2f}".replace(".", ",")
    valor_total.config(text=f"Total: R$ {total_formatado}")

# Função para novo pedido
def novo_pedido():
    hamburguer.set(False)
    batata.set(False)
    refrigerante.set(False)
    suco.set(False)
    gorjeta.set(False)
    valor_total.config(text="Total: R$ 0,00")

# Texto "Pedido de Lanchonete"
tk.Label(janela, text="Pedido de Lanchonete", font=("Arial", 22, "bold")).pack(pady=15)

# Texto "Cardápio"
tk.Label(janela, text="Cardápio:", font=("Arial", 14, "bold")).place(x=30, y=70)

# Checkbutton do hambúrguer
tk.Checkbutton(janela, text="Hambúrguer - R$ 18,00", variable=hamburguer, font=("Arial", 13)).place(x=50, y=110)

# Checkbutton da batata frita
tk.Checkbutton(janela, text="Batata frita - R$ 10,00", variable=batata, font=("Arial", 13)).place(x=50, y=145)

# Checkbutton do refrigerante
tk.Checkbutton(janela, text="Refrigerante - R$ 6,00", variable=refrigerante, font=("Arial", 13)).place(x=50, y=180)

# Checkbutton do suco
tk.Checkbutton(janela, text="Suco - R$ 7,00", variable=suco, font=("Arial", 13)).place(x=50, y=215)

# Checkbutton da gorjeta 
tk.Checkbutton(janela, text="Adicionar gorjeta de 10%", variable=gorjeta, font=("Arial", 13)).place(x=50, y=260)

# Valor total
valor_total = tk.Label(janela, text="Total: R$ 0,00", font=("Arial", 16, "bold"))
valor_total.place(x=30, y=310)

# Botão Calcular total
tk.Button(janela, text="Calcular total", font=("Arial", 13, "bold"), bg="lightgrey", command=calcular_total).place(x=30, y=360)

# Botão Novo pedido
tk.Button(janela, text="Novo pedido", font=("Arial", 13, "bold"), bg="lightgrey", command=novo_pedido).place(x=180, y=360)

janela.resizable(False, False)
janela.mainloop()