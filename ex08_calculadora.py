import tkinter as tk
from tkinter import messagebox

# Criação da janela
janela = tk.Tk()
janela.title("Calculadora com Quatro Operações")
janela.geometry("420x420")

# Função para ler e validar os números
def ler_numeros():
    try:
        n1 = num1.get().replace(",", ".")
        n2 = num2.get().replace(",", ".")

        if n1 == "" or n2 == "":
            messagebox.showerror("Erro", "Preencha os dois números!")
            return None

        return float(n1), float(n2)

    except ValueError:
        messagebox.showerror("Erro", "Digite apenas números válidos!\nUse ponto ou vírgula para decimais.")
        return None

# Função para somar
def somar():
    numeros = ler_numeros()
    if numeros is None:
        return
    n1, n2 = numeros
    resultado = n1 + n2
    label_resultado.config(text=f"Resultado: {resultado}")
    label_ultima.config(text=f"{n1} + {n2} = {resultado}")

# Função para subtrair
def subtrair():
    numeros = ler_numeros()
    if numeros is None:
        return
    n1, n2 = numeros
    resultado = n1 - n2
    label_resultado.config(text=f"Resultado: {resultado}")
    label_ultima.config(text=f"{n1} - {n2} = {resultado}")

# Função para multiplicar
def multiplicar():
    numeros = ler_numeros()
    if numeros is None:
        return
    n1, n2 = numeros
    resultado = n1 * n2
    label_resultado.config(text=f"Resultado: {resultado}")
    label_ultima.config(text=f"{n1} × {n2} = {resultado}")

# Função para dividir
def dividir():
    numeros = ler_numeros()
    if numeros is None:
        return
    n1, n2 = numeros

    if n2 == 0:
        messagebox.showwarning("Aviso", "Não é possível dividir por zero!")
        return

    resultado = n1 / n2
    label_resultado.config(text=f"Resultado: {resultado}")
    label_ultima.config(text=f"{n1} ÷ {n2} = {resultado}")

# Função para potência
def potencia():
    numeros = ler_numeros()
    if numeros is None:
        return
    n1, n2 = numeros
    resultado = n1 ** n2
    label_resultado.config(text=f"Resultado: {resultado}")
    label_ultima.config(text=f"{n1} ** {n2} = {resultado}")

# Função para limpar os campos e resultados
def limpar():
    num1.delete(0, tk.END)
    num2.delete(0, tk.END)
    label_resultado.config(text="Resultado: ")
    label_ultima.config(text="Última conta: ")

# Texto "Calculadora"
tk.Label(janela, text="Calculadora", font=("Arial", 22, "bold")).pack(pady=15)

# Frame para os campos
frame_entrada = tk.Frame(janela)
frame_entrada.pack(pady=10)

# Texto "Número 1"
tk.Label(frame_entrada, text="Número 1:", font=("Arial", 13)).grid(row=0, column=0, padx=5, pady=5, sticky="e")

# Campo para digitar o número 1
num1 = tk.Entry(frame_entrada, font=("Arial", 14), width=15)
num1.grid(row=0, column=1, padx=5, pady=5)

# Texto "Número 2"
tk.Label(frame_entrada, text="Número 2:", font=("Arial", 13)).grid(row=1, column=0, padx=5, pady=5, sticky="e")

# Campo para digitar o número 2
num2 = tk.Entry(frame_entrada, font=("Arial", 14), width=15)
num2.grid(row=1, column=1, padx=5, pady=5)

# Frame dos botões de operação
frame_botoes = tk.Frame(janela)
frame_botoes.pack(pady=15)

# Botão de Adição
tk.Button(frame_botoes, text="+", font=("Arial", 16, "bold"), width=5, bg="lightgrey", command=somar).grid(row=0, column=0, padx=8, pady=5)

# Botão de Subtração
tk.Button(frame_botoes, text="-", font=("Arial", 16, "bold"), width=5, bg="lightgrey", command=subtrair).grid(row=0, column=1, padx=8, pady=5)

# Botão de Multiplicação
tk.Button(frame_botoes, text="×", font=("Arial", 16, "bold"), width=5, bg="lightgrey", command=multiplicar).grid(row=0, column=2, padx=8, pady=5)

# Botão de Divisão
tk.Button(frame_botoes, text="÷", font=("Arial", 16, "bold"), width=5, bg="lightgrey", command=dividir).grid(row=0, column=3, padx=8, pady=5)

# Botão de Potência 
tk.Button(frame_botoes, text="**", font=("Arial", 16, "bold"), width=5, bg="lightgrey", command=potencia).grid(row=1, column=1, columnspan=2, pady=8)

# Frame do resultado 
frame_resultado = tk.Frame(janela)
frame_resultado.pack(pady=15)

# Texto "Resultado"
label_resultado = tk.Label(frame_resultado, text="Resultado: ", font=("Arial", 16, "bold"))
label_resultado.pack()

# Texto "Última conta"
label_ultima = tk.Label(frame_resultado, text="Última conta: ", font=("Arial", 12))
label_ultima.pack(pady=8)

# Botão limpar
tk.Button(frame_resultado, text="Limpar", font=("Arial", 13, "bold"), bg="lightgrey", command=limpar).pack()

janela.resizable(False, False)
janela.mainloop()