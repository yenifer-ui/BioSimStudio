import tkinter as tk
from tkinter import ttk

# Crear ventana
ventana = tk.Tk()
ventana.title("🧬 BioSim Studio")
ventana.geometry("700x600")

# Título
titulo = tk.Label(
    ventana,
    text="Simulador Needleman-Wunsch",
    font=("Arial", 18, "bold")
)
titulo.pack(pady=10)

# ---------- Secuencia 1 ----------

tk.Label(
    ventana,
    text="Secuencia 1"
).pack()

entrada1 = tk.Entry(
    ventana,
    width=40
)

entrada1.pack()

# ---------- Secuencia 2 ----------

tk.Label(
    ventana,
    text="Secuencia 2"
).pack()

entrada2 = tk.Entry(
    ventana,
    width=40
)

entrada2.pack()

# ---------- Puntajes ----------

frame = tk.Frame(ventana)
frame.pack(pady=15)

tk.Label(frame,text="Match").grid(row=0,column=0)

match = tk.Entry(frame,width=5)
match.insert(0,"1")
match.grid(row=0,column=1)

tk.Label(frame,text="Mismatch").grid(row=0,column=2)

mismatch = tk.Entry(frame,width=5)
mismatch.insert(0,"-1")
mismatch.grid(row=0,column=3)

tk.Label(frame,text="Gap").grid(row=0,column=4)

gap = tk.Entry(frame,width=5)
gap.insert(0,"-2")
gap.grid(row=0,column=5)

# ---------- Botón ----------

boton = tk.Button(
    ventana,
    text="Construir matriz"
)

boton.pack(pady=20)

# ---------- Área de resultados ----------

resultado = tk.Text(
    ventana,
    width=70,
    height=15
)

resultado.pack()

ventana.mainloop()