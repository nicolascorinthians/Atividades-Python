import tkinter as tk
from tkinter import messagebox

# Criação da janela
janela = tk.Tk()
janela.title("Mudando o Visual da Janela")
janela.geometry("520x480")
janela.config(bg="lightblue")   

# Variáveis
cor = tk.StringVar(value="lightblue")
tamanho = tk.IntVar(value=16)
negrito = tk.BooleanVar(value=False)

# Função que atualiza o visual 
def atualizar():
    cor_escolhida = cor.get()
    tam = tamanho.get()

    # Define o estilo da fonte 
    if negrito.get():
        fonte = ("Arial", tam, "bold")
    else:
        fonte = ("Arial", tam)

    # Atualiza a cor de fundo da janela
    janela.config(bg=cor_escolhida)

    # Atualiza a cor de fundo dos widgets
    titulo.config(bg=cor_escolhida)
    texto.config(bg=cor_escolhida, font=fonte)
    label_cor.config(bg=cor_escolhida)
    label_tamanho.config(bg=cor_escolhida)
    label_status.config(bg=cor_escolhida, text=f"Cor: {cor_escolhida}  ·  Letra: {tam}")

    
    for rb in radiobuttons:
        rb.config(bg=cor_escolhida)
    check_negrito.config(bg=cor_escolhida)

# Função para restaurar 
def restaurar():
    cor.set("lightblue")
    tamanho.set(16)
    negrito.set(False)
    atualizar()

# Texto "Personalize a Janela"
titulo = tk.Label(janela, text="Personalize a Janela", font=("Arial", 20, "bold"), bg="lightblue")
titulo.pack(pady=15)

# Texto "Este é meu texto"
texto = tk.Label(janela, text="Este é o meu texto", font=("Arial", 16), bg="lightblue")
texto.pack(pady=20)

# Texto "Cor de fundo"
label_cor = tk.Label(janela, text="Cor de fundo:", font=("Arial", 13, "bold"), bg="lightblue")
label_cor.place(x=40, y=160)

# Radiobutton azul claro
rb1 = tk.Radiobutton(janela, text="Azul claro", variable=cor, value="lightblue", command=atualizar, font=("Arial", 12), bg="lightblue")
rb1.place(x=50, y=190)

# Radiobutton verde claro
rb2 = tk.Radiobutton(janela, text="Verde claro", variable=cor, value="lightgreen", command=atualizar, font=("Arial", 12), bg="lightblue")
rb2.place(x=50, y=220)

# Radiobutton amarelo
rb3 = tk.Radiobutton(janela, text="Amarelo", variable=cor, value="lightyellow", command=atualizar, font=("Arial", 12), bg="lightblue")
rb3.place(x=50, y=250)

# Radiobutton rosa
rb4 = tk.Radiobutton(janela, text="Rosa", variable=cor, value="pink", command=atualizar, font=("Arial", 12), bg="lightblue")
rb4.place(x=50, y=280)

# Texto "Tamanho da letra"
label_tamanho = tk.Label(janela, text="Tamanho da letra:", font=("Arial", 13, "bold"), bg="lightblue")
label_tamanho.place(x=260, y=160)

# Radiobutton pequena (12)
rb5 = tk.Radiobutton(janela, text="Pequena (12)", variable=tamanho, value=12, command=atualizar, font=("Arial", 12), bg="lightblue")
rb5.place(x=270, y=190)

# Radiobutton média (16)
rb6 = tk.Radiobutton(janela, text="Média (16)", variable=tamanho, value=16, command=atualizar, font=("Arial", 12), bg="lightblue")
rb6.place(x=270, y=220)

# Radiobutton grande (22)
rb7 = tk.Radiobutton(janela, text="Grande (22)", variable=tamanho, value=22, command=atualizar, font=("Arial", 12), bg="lightblue")
rb7.place(x=270, y=250)

# Checkbutton negrito
check_negrito = tk.Checkbutton(janela, text="Negrito", variable=negrito, command=atualizar, font=("Arial", 12), bg="lightblue")
check_negrito.place(x=270, y=290)

# Lista com todos os radiobuttons
radiobuttons = [rb1, rb2, rb3, rb4, rb5, rb6, rb7]

# Texto que mostra a cor e o tamnho atual 
label_status = tk.Label(janela, text="Cor: lightblue  ·  Letra: 16", font=("Arial", 12), bg="lightblue")
label_status.place(x=40, y=340)

# Botão Restaurar
tk.Button(janela, text="Restaurar", font=("Arial", 13, "bold"), bg="lightgrey", command=restaurar).place(x=200, y=400)

janela.resizable(False, False)
janela.mainloop()