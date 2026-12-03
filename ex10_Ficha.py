import tkinter as tk
from tkinter import messagebox
from tkinter import ttk

# Criação da janela
janela = tk.Tk()
janela.title("Ficha de Cadastro de Aluno")
janela.geometry("680x520")

# Variáveis 
nome_var = tk.StringVar()
turma_var = tk.StringVar()
periodo_var = tk.StringVar(value="")         
interesse_prog = tk.BooleanVar()
interesse_redes = tk.BooleanVar()
interesse_design = tk.BooleanVar()
aceito_regras = tk.BooleanVar()

# Função de validação 
def validar():
    nome = nome_var.get().strip()

    if nome == "":
        messagebox.showwarning("Aviso", "Digite o nome completo!")
        return False

    if turma_var.get() == "":
        messagebox.showwarning("Aviso", "Selecione a turma!")
        return False

    if periodo_var.get() == "":
        messagebox.showwarning("Aviso", "Selecione o período!")
        return False

    if not aceito_regras.get():
        messagebox.showwarning("Aviso", "Você precisa aceitar as regras!")
        return False

    return True

# Função de cadastrar 
def cadastrar():
    if not validar():
        return

    nome = nome_var.get().strip()
    turma = turma_var.get()
    periodo = periodo_var.get()

    # Monta a lista de interesses
    interesses = []
    if interesse_prog.get():
        interesses.append("Programação")
    if interesse_redes.get():
        interesses.append("Redes")
    if interesse_design.get():
        interesses.append("Design")

    if interesses:
        texto_interesses = ", ".join(interesses)
    else:
        texto_interesses = "Nenhum"

    # Mostra o resumo
    resumo = f"Nome: {nome}\nTurma: {turma}\nPeríodo: {periodo}\nInteresses: {texto_interesses}"
    messagebox.showinfo("Cadastro realizado!", resumo)

    # Adiciona no Listbox 
    lista_alunos.insert(tk.END, f"{nome} - {turma}")

# Função de limpar 
def limpar():
    nome_var.set("")
    turma_var.set("")
    periodo_var.set("")
    interesse_prog.set(False)
    interesse_redes.set(False)
    interesse_design.set(False)
    aceito_regras.set(False)

# Função de sair 
def sair():
    pergunta = messagebox.askyesno("Sair", "Deseja realmente sair?")
    if pergunta == True:
        janela.destroy()

# Função para remover aluno selecionado 
def remover_selecionado():
    selecionado = lista_alunos.curselection()

    if selecionado:
        lista_alunos.delete(selecionado)
    else:
        messagebox.showinfo("Aviso", "Selecione um aluno para remover")

# Texto "Ficha de Cadastro de Aluno"
tk.Label(janela, text="Ficha de Cadastro de Aluno", font=("Arial", 20, "bold")).pack(pady=12)

# Frame para os campos do formulário
frame = tk.Frame(janela)
frame.pack(pady=5)

# Texto "Nome completo" e Entry
tk.Label(frame, text="Nome completo:", font=("Arial", 12)).grid(row=0, column=0, sticky="e", padx=8, pady=6)
entry_nome = tk.Entry(frame, textvariable=nome_var, font=("Arial", 12), width=30)
entry_nome.grid(row=0, column=1, columnspan=2, sticky="w", pady=6)

# Combobox de turmas
tk.Label(frame, text="Turma:", font=("Arial", 12)).grid(row=1, column=0, sticky="e", padx=8, pady=6)
combo_turma = ttk.Combobox(frame, textvariable=turma_var, values=["1MI", "1MA", "1ML"], state="readonly", font=("Arial", 12), width=10)
combo_turma.grid(row=1, column=1, sticky="w", pady=6)

# Texto "Período"
tk.Label(frame, text="Período:", font=("Arial", 12)).grid(row=2, column=0, sticky="e", padx=8, pady=6)

# Frame para os RadioButtons de período
frame_periodo = tk.Frame(frame)
frame_periodo.grid(row=2, column=1, columnspan=2, sticky="w")

# RadioButton manhã
tk.Radiobutton(frame_periodo, text="Manhã", variable=periodo_var, value="Manhã", font=("Arial", 11)).pack(side="left", padx=5)

# RadioButton tarde
tk.Radiobutton(frame_periodo, text="Tarde", variable=periodo_var, value="Tarde", font=("Arial", 11)).pack(side="left", padx=5)

# RadioButton noite
tk.Radiobutton(frame_periodo, text="Noite", variable=periodo_var, value="Noite", font=("Arial", 11)).pack(side="left", padx=5)

# Texto "Interesses" 
tk.Label(frame, text="Interesses:", font=("Arial", 12)).grid(row=3, column=0, sticky="e", padx=8, pady=6)

# Frame para os Checkbuttons de interesses
frame_interesses = tk.Frame(frame)
frame_interesses.grid(row=3, column=1, columnspan=2, sticky="w")

# Checkbutton Programação
tk.Checkbutton(frame_interesses, text="Programação", variable=interesse_prog, font=("Arial", 11)).pack(side="left", padx=5)

# Checkbutton Redes
tk.Checkbutton(frame_interesses, text="Redes", variable=interesse_redes, font=("Arial", 11)).pack(side="left", padx=5)

# Checkbutton Design
tk.Checkbutton(frame_interesses, text="Design", variable=interesse_design, font=("Arial", 11)).pack(side="left", padx=5)

# Checkbutton para aceitar regras
tk.Checkbutton(frame, text="Li e aceito as regras", variable=aceito_regras, font=("Arial", 11)).grid(row=4, column=1, sticky="w", pady=10)

# Frame para os botões
frame_botoes = tk.Frame(janela)
frame_botoes.pack(pady=12)

# Button cadastrar
tk.Button(frame_botoes, text="Cadastrar", font=("Arial", 12, "bold"), bg="lightgrey", width=12, command=cadastrar).grid(row=0, column=0, padx=8)

# Button limpar
tk.Button(frame_botoes, text="Limpar", font=("Arial", 12, "bold"), bg="lightgrey", width=12, command=limpar).grid(row=0, column=1, padx=8)

# Button sair
tk.Button(frame_botoes, text="Sair", font=("Arial", 12, "bold"), bg="lightgrey", width=12, command=sair).grid(row=0, column=2, padx=8)

# Texto "Alunos cadastrados"
tk.Label(janela, text="Alunos cadastrados:", font=("Arial", 12, "bold")).pack(pady=(10, 0))

#  Listbox de alunos cadastrados
lista_alunos = tk.Listbox(janela, font=("Arial", 12), width=50, height=6)
lista_alunos.pack(pady=5)

# Button para remover aluno selecionado
tk.Button(janela, text="Remover selecionado", font=("Arial", 11), bg="lightgrey", command=remover_selecionado).pack(pady=5)

janela.resizable(False, False)
janela.mainloop()