import tkinter as tk
from tkinter import messagebox

# Criação da janela
janela = tk.Tk()
janela.title("Bloco de Notas Simples")
janela.geometry("620x480")

# Função para contar palavras e caracteres
def contar_palavras():
    conteudo = texto.get("1.0", "end-1c")

    if conteudo.strip() == "":
        messagebox.showwarning("Aviso", "Não há nada escrito!")
        return

    palavras = len(conteudo.split())
    caracteres = len(conteudo)

    messagebox.showinfo("Contagem", f"Palavras: {palavras}\nCaracteres: {caracteres}")
    
   
# Função para transformar o texto em maiúsculas
def maiusculas():
    conteudo = texto.get("1.0", "end-1c")

    if conteudo.strip() == "":
        messagebox.showwarning("Aviso", "Não há nada escrito!")
        return

    texto.delete("1.0", "end")
    texto.insert("1.0", conteudo.upper())

# Função para limpar o texto
def limpar():
    pergunta = messagebox.askyesno("Aviso", "Deseja apagar todo o texto?")

    if pergunta == True:
        texto.delete("1.0", "end")
        label_caracteres.config(text="Caracteres: 0")

# Função para sair do programa
def sair():
    pergunta = messagebox.askyesno("Sair", "Deseja realmente sair?")

    if pergunta == True:
        janela.destroy()

# Texto "Bloco de Notas"
tk.Label(janela, text="Bloco de Notas", font=("Arial", 22, "bold")).pack(pady=15)

# Área de texto
texto = tk.Text(janela, width=50, height=12, font=("Arial", 13))
texto.pack(pady=10)

# Frame dos botões
frame_botoes = tk.Frame(janela)
frame_botoes.pack(pady=10)

# Botão Contar palavras
tk.Button(frame_botoes, text="Contar palavras", font=("Arial", 12), bg="lightgrey", command=contar_palavras).grid(row=0, column=0, padx=8)

# Botão Maiúsculas
tk.Button(frame_botoes, text="Maiúsculas", font=("Arial", 12), bg="lightgrey",command=maiusculas).grid(row=0, column=1, padx=8)

# Botão Limpar
tk.Button(frame_botoes, text="Limpar", font=("Arial", 12), bg="lightgrey", command=limpar).grid(row=0, column=2, padx=8)

# Botão Sair
tk.Button(frame_botoes, text="Sair", font=("Arial", 12), bg="lightgrey", command=sair).grid(row=0, column=3, padx=8)


janela.resizable(False, False)
janela.mainloop()