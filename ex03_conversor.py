
import tkinter as tk
from tkinter import messagebox

# Criação da janela
janela = tk.Tk()
janela.title("Conversor de Temperatura")
janela.geometry("420x250")

# Função para converter Celsius para Fahrenheit e messagebox de erro
def converter_celsius():
    try:
        valor = float(temperatura.get().replace(",", "."))
        resultado_fahrenheit = (valor * 9 / 5) + 32
        resultado.config(text=f"{valor:.1f} °C = {resultado_fahrenheit:.1f} °F")
    except ValueError:
        messagebox.showerror("Erro", "Somente números")

# Função para converter Fahrenheit para Celsius e messagebox de erro
def converter_fahrenheit():
    try:
        valor = float(temperatura.get().replace(",", "."))
        resultado_celsius = (valor - 32) * 5 / 9

        resultado.config(text=f"{valor:.1f} °F = {resultado_celsius:.1f} °C")
    except ValueError:
        messagebox.showerror("Erro", "Somente números")

# Função para limpar o campo Temperatura
def limpar():
    temperatura.delete(0, tk.END)
    resultado.config(text="")

# Texto "Temperatura"
tk.Label(janela,text="Temperatura:",font=("Arial", 16)).grid(row=2, column=0)

# Campo para converter a temperatura
temperatura = tk.Entry(janela, font=("Arial", 16))
temperatura.grid(row=2, column=1)

# Botão para converter de Celsius para Fahrenheit
tk.Button(janela,text="Celsius para Fahrenheit",font=("Arial", 12),command=converter_celsius).grid(row=4, column=0)

# Botão para converter de Celsius para Fahrenheit
tk.Button(janela,text="Fahrenheit para Celsius",font=("Arial", 12),command=converter_fahrenheit).grid(row=4, column=1)

# Resultado do calculo
resultado = tk.Label(janela,text="",font=("Arial", 16, "bold"))
resultado.grid(row=6, column=1)

# Botão para limpar o campo Temperatura
tk.Button(janela,text="Limpar",font=("Arial", 12),command=limpar).grid(row=6, column=0)

janela.resizable(False, False)
janela.mainloop()
