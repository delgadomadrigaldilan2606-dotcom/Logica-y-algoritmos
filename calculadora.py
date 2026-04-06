import tkinter as tk
from tkinter import messagebox
import itertools

# ---------------- VARIABLES ----------------
resultado = None

# ---------------- FUNCIONES MATEMÁTICAS ----------------

def suma():
    try:
        a = float(entry1.get())
        b = float(entry2.get())
        resultado.set(a + b)
    except:
        error()

def resta():
    try:
        a = float(entry1.get())
        b = float(entry2.get())
        resultado.set(a - b)
    except:
        error()

def multiplicacion():
    try:
        a = float(entry1.get())
        b = float(entry2.get())
        resultado.set(a * b)
    except:
        error()

def division():
    try:
        a = float(entry1.get())
        b = float(entry2.get())
        if b == 0:
            resultado.set("No se puede dividir entre 0")
        else:
            resultado.set(a / b)
    except:
        error()

def potencia():
    try:
        a = float(entry1.get())
        b = float(entry2.get())
        resultado.set(a ** b)
    except:
        error()

# ---------------- FUNCIONES CONJUNTOS ----------------

def obtener_conjuntos():
    A = set(map(int, entry1.get().split(",")))
    B = set(map(int, entry2.get().split(",")))
    return A, B

def union():
    try:
        A, B = obtener_conjuntos()
        resultado.set(str(A | B))
    except:
        error()

def interseccion():
    try:
        A, B = obtener_conjuntos()
        resultado.set(str(A & B))
    except:
        error()

def diferencia():
    try:
        A, B = obtener_conjuntos()
        resultado.set(str(A - B))
    except:
        error()

def diferencia_simetrica():
    try:
        A, B = obtener_conjuntos()
        resultado.set(str(A ^ B))
    except:
        error()

def producto_cartesiano():
    try:
        A, B = obtener_conjuntos()
        prod = {(a, b) for a in A for b in B}
        resultado.set(str(prod))
    except:
        error()

# ---------------- FUNCIONES LÓGICAS ----------------

def obtener_logicos():
    p = entry1.get() == "True"
    q = entry2.get() == "True"
    return p, q

def AND():
    try:
        p, q = obtener_logicos()
        resultado.set(str(p and q))
    except:
        error()

def OR():
    try:
        p, q = obtener_logicos()
        resultado.set(str(p or q))
    except:
        error()

def NOT():
    try:
        p = entry1.get() == "True"
        resultado.set(str(not p))
    except:
        error()

def condicional():
    try:
        p, q = obtener_logicos()
        resultado.set(str((not p) or q))
    except:
        error()

def bicondicional():
    try:
        p, q = obtener_logicos()
        resultado.set(str(p == q))
    except:
        error()

# ---------------- CLASIFICACIÓN ----------------

def clasificar():
    resultados = []
    for p, q in itertools.product([True, False], repeat=2):
        expresion = (not (p and q)) or p
        resultados.append(expresion)

    if all(resultados):
        resultado.set("Tautología")
    elif not any(resultados):
        resultado.set("Contradicción")
    else:
        resultado.set("Contingencia")

# ---------------- ERRORES ----------------

def error():
    messagebox.showerror("Error", "Entrada inválida")

# ---------------- MODOS ----------------

def limpiar_botones():
    for widget in frame_botones.winfo_children():
        widget.destroy()

def modo_matematicas():
    limpiar_botones()
    label1.config(text="Número 1")
    label2.config(text="Número 2")

    tk.Button(frame_botones, text="Suma", command=suma).pack(fill="x")
    tk.Button(frame_botones, text="Resta", command=resta).pack(fill="x")
    tk.Button(frame_botones, text="Multiplicación", command=multiplicacion).pack(fill="x")
    tk.Button(frame_botones, text="División", command=division).pack(fill="x")
    tk.Button(frame_botones, text="Potencia", command=potencia).pack(fill="x")

def modo_conjuntos():
    limpiar_botones()
    label1.config(text="A (1,2,3)")
    label2.config(text="B (1,2,3)")

    tk.Button(frame_botones, text="Unión", command=union).pack(fill="x")
    tk.Button(frame_botones, text="Intersección", command=interseccion).pack(fill="x")
    tk.Button(frame_botones, text="Diferencia", command=diferencia).pack(fill="x")
    tk.Button(frame_botones, text="Dif. Simétrica", command=diferencia_simetrica).pack(fill="x")
    tk.Button(frame_botones, text="Prod. Cartesiano", command=producto_cartesiano).pack(fill="x")

def modo_logica():
    limpiar_botones()
    label1.config(text="p (True/False)")
    label2.config(text="q (True/False)")

    tk.Button(frame_botones, text="AND", command=AND).pack(fill="x")
    tk.Button(frame_botones, text="OR", command=OR).pack(fill="x")
    tk.Button(frame_botones, text="NOT", command=NOT).pack(fill="x")
    tk.Button(frame_botones, text="Condicional", command=condicional).pack(fill="x")
    tk.Button(frame_botones, text="Bicondicional", command=bicondicional).pack(fill="x")

def modo_clasificacion():
    limpiar_botones()
    label1.config(text="---")
    label2.config(text="---")

    tk.Button(frame_botones, text="Clasificar", command=clasificar).pack(fill="x")

# ---------------- INTERFAZ ----------------

ventana = tk.Tk()
ventana.title("Calculadora Completa")
ventana.geometry("450x500")

resultado = tk.StringVar()

tk.Label(ventana, text="MENÚ PRINCIPAL", font=("Arial", 14)).pack()

tk.Button(ventana, text="Matemáticas", command=modo_matematicas).pack(fill="x")
tk.Button(ventana, text="Conjuntos", command=modo_conjuntos).pack(fill="x")
tk.Button(ventana, text="Lógica", command=modo_logica).pack(fill="x")
tk.Button(ventana, text="Clasificación", command=modo_clasificacion).pack(fill="x")

label1 = tk.Label(ventana, text="Dato 1")
label1.pack()
entry1 = tk.Entry(ventana)
entry1.pack()

label2 = tk.Label(ventana, text="Dato 2")
label2.pack()
entry2 = tk.Entry(ventana)
entry2.pack()

frame_botones = tk.Frame(ventana)
frame_botones.pack(pady=10)

tk.Label(ventana, text="Resultado:", font=("Arial", 12)).pack()
tk.Label(ventana, textvariable=resultado, font=("Arial", 12)).pack()

ventana.mainloop()