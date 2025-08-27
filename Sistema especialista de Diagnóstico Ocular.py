
import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
import pandas as pd
import logging

# Configuração do logging
logging.basicConfig(filename="diagnostico_ocular.log", level=logging.INFO, format="%(asctime)s:%(levelname)s:%(message)s")

# Função para carregar a base de conhecimento
def carregar_base_conhecimento(filepath):
    return pd.read_excel(filepath)

# Função para mostrar uma mensagem com o diagnóstico
def mostrar_diagnostico():
    sintomas = {variavel: var.get() for variavel, var in variaveis_entrada.items()}
    
    for variavel, var in variaveis_entrada.items():
        sintomas[variavel] = var.get()       
   
    print (sintomas)
    # Adicionando depuração
    print("Sintomas selecionados:", sintomas)
    logging.info(f"Sintomas selecionados: {sintomas}")

    if not any(sintomas.values()):
        messagebox.showwarning("Aviso", "Por favor, selecione pelo menos um sintoma.")
        return

    diagnosticos = []
    for problema, regra in base_conhecimento.iterrows():
        condicao = all((regra[variavel] == 1 and sintomas[variavel] == 1) or (regra[variavel] == 0 and sintomas[variavel] == 0) for variavel in variaveis_entrada.keys())
        print("Regra:", regra[variaveis_entrada.keys()], "Condição:", condicao)
        if condicao:
            diagnosticos.extend(regra[6:][regra[6:] == 1].index)

    if diagnosticos:
        diagnostico = "Diagnóstico: " + ", ".join(diagnosticos)
        messagebox.showinfo("Diagnóstico", diagnostico)
        logging.info(f"Sintomas: {sintomas} -> Diagnóstico: {diagnostico}")
    else:
        diagnostico = "Nenhum problema identificado."
        messagebox.showinfo("Diagnóstico", diagnostico)
        logging.info(f"Sintomas: {sintomas} -> Diagnóstico: {diagnostico}")

# Função principal para criar a interface gráfica
def criar_interface(root):    
    root.title("Diagnóstico de Doenças Oculares")

    # Estilo ttk
    style = ttk.Style()
    style.configure("TLabel", padding=6)
    style.configure("TButton", padding=6)
    style.configure("TCheckbutton", padding=6)

    # Adicionando um título
    titulo = ttk.Label(root, text="Selecione os sintomas de Doenças Oculares:")
    titulo.pack(pady=10)

    # Criando um quadro (frame) para agrupar os elementos
    frame = ttk.Frame(root)
    frame.pack(padx=60, pady=20)

    # Criando caixas de seleção para os sintomas a partir dos nomes das variáveis de entrada
    check_boxes = []
    for variavel, var in variaveis_entrada.items():
        check_box = ttk.Checkbutton(frame, text=variavel, variable=var)
        check_box.grid(row=nomes_variaveis_entrada.get_loc(variavel), column=0, sticky="w")
        check_boxes.append(check_box)

    # Adicionando uma área de descrição para os sintomas
    descricao_label = ttk.Label(frame, text="Descrição dos sintomas:")
    descricao_label.grid(row=len(nomes_variaveis_entrada), column=0, sticky="w", pady=10)
    descricao_text = tk.Text(frame, height=5, width=50)
    descricao_text.grid(row=len(nomes_variaveis_entrada) + 1, column=0, pady=10)

    # Botão para realizar o diagnóstico
    botao_diagnostico = ttk.Button(frame, text="Realizar Diagnóstico", command=mostrar_diagnostico)
    botao_diagnostico.grid(row=len(nomes_variaveis_entrada) + 2, column=0, pady=10)

    # Iniciando a interface
    root.mainloop()

# Inicializar a janela raiz antes de criar variáveis do tkinter
root = tk.Tk()
root.withdraw()  # Ocultar a janela raiz enquanto as variáveis são criadas

# Carregar a base de conhecimento
base_conhecimento = carregar_base_conhecimento("Base2_S3.xlsx")
nomes_variaveis_entrada = base_conhecimento.columns[:6]  # Seis sintomas

# Criando variáveis de controle para as caixas de seleção das variáveis de entrada
variaveis_entrada = {coluna: tk.IntVar() for coluna in nomes_variaveis_entrada}

# Fechar a janela raiz oculta
root.deiconify()  # Reexibe a janela principal

# Executar a interface gráfica
criar_interface(root)

