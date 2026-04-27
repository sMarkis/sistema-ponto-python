import tkinter as tk
from tkinter import messagebox
import datetime
import csv

def salvar_registro():
    matricula = entry_matricula.get()
    
    # não vai deixar registrar sem matricula
    if not matricula.strip():
        messagebox.showwarning("Erro", "A matrícula é obrigatória")
        return
    
    agora = datetime.datetime.now()
    data = agora.strftime("%d/%m/%Y")
    hora = agora.strftime("%H:%M")

    #incluir ao arquivo CSV = excel

    try:
        with open("pontos_registrados.csv", "a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow([matricula, data, hora])

        messagebox.showinfo("Sucesso" , f"Ponto Registrado!\nMatrícula: {matricula}\nData: {data}\nHora: {hora}")
        entry_matricula.delete(0, tk.END) #limpa o campo após o registro

    except Exception as e:
        messagebox.showerror("Erro", f"Não foi possível registrar o ponto: {e}")

#janela principal
janela = tk.Tk()
janela.title("Sistema de Ponto 1.0")
janela.geometry("300x200")

#Interface
label_instrucao = tk.Label(janela, text="Matrícula:", font=("Arial", 12))
label_instrucao.pack(pady=10)

entry_matricula = tk.Entry(janela, font=("Arial", 12))
entry_matricula.pack(pady=5)

botao_registro = tk.Button(janela, text="Registrar", font=("Arial", 12, "bold"), command=salvar_registro, bg="#4CAF50", fg="white", width=10, height=2)
botao_registro.pack(pady=20)

janela.mainloop()