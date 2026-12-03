import tkinter as tk
from tkinter import messagebox

# Criação da janela
janela = tk.Tk()
janela.title("Tela de Login")
janela.geometry("400x350")

# Variável para armazenar as tentativas
tentativas = 0

# Usuário e senha corretos para entrar
usuario_correto = "aluno"
senha_correta = "1234"

# Função para verificar se o que foi digitado está correto 
# e para aumentar e concluir o número de tentativas
def entrar():
    global tentativas

    usuario_digitado = usuario.get()
    senha_digitada = senha.get()

    if usuario_digitado == "" or senha_digitada == "":
        messagebox.showwarning("Atenção", "Preencha todos os campos")

    elif usuario_digitado == usuario_correto and senha_digitada == senha_correta:
        messagebox.showinfo("Login", f"Bem-vindo(a), {usuario_digitado}!")

    else:
        tentativas += 1
        messagebox.showerror("Erro", "Usuário ou senha incorretos")

        if tentativas == 3:
            messagebox.showerror("Acesso bloqueado", "Você atingiu o limite de tentativas.")
            janela.destroy()

# Função para limpar os campos usuário e senha
def limpar():
    usuario.delete(0, tk.END)
    senha.delete(0, tk.END)

# Texto "Tela de Login"
tk.Label(janela,text="Tela de Login",font=("Arial", 22, "bold")).pack(pady=15)

# Texto "Usuário"
tk.Label(janela, text="Usuário:", font=("Arial", 14)).pack(pady=5)

# Campo para digitar o usuário
usuario = tk.Entry(janela, font=("Arial", 14))
usuario.pack(pady=5)

# Texto "Senha"
tk.Label(janela, text="Senha:", font=("Arial", 14)).pack(pady=5)

# Campo para digitar a senha
senha = tk.Entry(janela, font=("Arial", 14), show="*")
senha.pack(pady=5)

# Botão de entrar
tk.Button(janela,text="Entrar",font=("Arial", 12),command=entrar).pack(pady=10)

# Botão de limpar
tk.Button(janela,text="Limpar",font=("Arial", 12),command=limpar).pack(pady=5)


janela.resizable(False, False)
janela.mainloop()
