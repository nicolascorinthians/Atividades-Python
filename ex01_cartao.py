import tkinter as tk 

janela = tk.Tk()
janela.geometry("360x200")
janela.title("Cartão de visita")
janela.config(bg="green")

faixa = tk.Frame(janela, bg="lightblue", width=2000, height=100).place(x=0)

tk.Label(janela, text="Nicolas Ferreira da Silva", font=("Arial", 18, "bold"), fg="red", bg="lightblue").pack()
tk.Label(janela, text="Informática", font=("Arial", 15, "bold"), fg="blue", bg="lightblue").pack()
tk.Label(janela, text="Etec Alberto Santos Dumont", font=("Arial", 14, "bold"), fg="darkorange", bg="lightblue").place(x=45, y=65)

tk.Button(janela, text="Fechar", bg="red", font=("Arial", 15, "bold"), command=janela.destroy).place(x=140, y=150)

janela.resizable(False,False)
janela.mainloop()