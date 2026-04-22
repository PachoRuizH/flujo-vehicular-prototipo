import tkinter as tk
from tkinter import messagebox
import time
from datetime import datetime

cola = []
vehiculos_atendidos = []

class Vehiculo:
    def __init__(self, placa):
        self.placa = placa
        self.turno = len(cola) + 1
        self.estado = "En espera"
        self.hora = datetime.now().strftime("%H:%M:%S")
        self.llegada = time.time()
        self.tiempo_espera = 0

def registrar():
    placa = entrada_placa.get()
    
    if placa == "":
        messagebox.showwarning("Error", "Ingrese una placa")
        return
    
    v = Vehiculo(placa)
    cola.append(v)
    
    actualizar_lista()
    
    messagebox.showinfo("Registro", f"Vehículo {placa} registrado\nTurno {v.turno}")
    entrada_placa.delete(0, tk.END)

def actualizar_lista():
    lista.delete(0, tk.END)
    for v in cola:
        lista.insert(tk.END, f"{v.turno} | {v.placa} | {v.estado} | {v.hora}")

def atender():
    for v in cola:
        if v.estado == "En espera":
            v.estado = "Atendido"
            v.tiempo_espera = time.time() - v.llegada
            vehiculos_atendidos.append(v)
            
            actualizar_lista()
            
            messagebox.showinfo(
                "Atención",
                f"{v.placa} atendido\nTiempo: {round(v.tiempo_espera,2)} s"
            )
            return
    
    messagebox.showinfo("Info", "No hay vehículos en espera")

def ver_metricas():
    total = len(vehiculos_atendidos)
    
    if total == 0:
        messagebox.showinfo("Métricas", "Aún no hay vehículos atendidos")
        return
    
    tiempo_total = sum(v.tiempo_espera for v in vehiculos_atendidos)
    promedio = tiempo_total / total
    
    messagebox.showinfo(
        "Métricas del sistema",
        f"Vehículos atendidos: {total}\n"
        f"Tiempo promedio: {round(promedio,2)} segundos"
    )

# Ventana
ventana = tk.Tk()
ventana.title("Sistema de Flujo Vehicular")
ventana.geometry("420x450")

# Título
tk.Label(ventana, text="Gestión de Flujo Vehicular", font=("Arial", 14)).pack(pady=10)

# Entrada
tk.Label(ventana, text="Placa del vehículo").pack()
entrada_placa = tk.Entry(ventana)
entrada_placa.pack(pady=5)

# Botones
tk.Button(ventana, text="Registrar", command=registrar, width=20).pack(pady=5)
tk.Button(ventana, text="Atender", command=atender, width=20).pack(pady=5)
tk.Button(ventana, text="Ver métricas", command=ver_metricas, width=20).pack(pady=5)

# Lista
lista = tk.Listbox(ventana, width=55)
lista.pack(pady=15)

ventana.mainloop()
