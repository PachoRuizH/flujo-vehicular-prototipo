import tkinter as tk
from tkinter import messagebox
import time
import threading
import random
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

def actualizar_lista():
    lista.delete(0, tk.END)
    for v in cola:
        lista.insert(tk.END, f"{v.turno} | {v.placa} | {v.estado} | {v.hora}")

def simular():
    def proceso():
        # Llegada de vehículos
        for i in range(10):
            placa = f"SIM{i+1}"
            v = Vehiculo(placa)
            cola.append(v)
            
            actualizar_lista()
            time.sleep(random.uniform(1, 2))
        
        # Atención
        for v in cola:
            if v.estado == "En espera":
                v.estado = "Atendido"
                v.tiempo_espera = time.time() - v.llegada
                vehiculos_atendidos.append(v)
                
                actualizar_lista()
                time.sleep(random.uniform(1, 2))
        
        messagebox.showinfo("Simulación", "Proceso finalizado")

    threading.Thread(target=proceso).start()

def ver_metricas():
    total = len(vehiculos_atendidos)
    
    if total == 0:
        messagebox.showinfo("Métricas", "No hay datos aún")
        return
    
    tiempo_total = sum(v.tiempo_espera for v in vehiculos_atendidos)
    promedio = tiempo_total / total
    
    messagebox.showinfo(
        "Resultados",
        f"Vehículos atendidos: {total}\n"
        f"Tiempo promedio: {round(promedio,2)} s"
    )

# Ventana
ventana = tk.Tk()
ventana.title("Flujo Vehicular automatizado")
ventana.geometry("450x450")

tk.Label(ventana, text="Simulación del Sistema", font=("Arial", 14)).pack(pady=10)

# Botones
tk.Button(ventana, text="Iniciar sistema", command=simular, width=25).pack(pady=10)
tk.Button(ventana, text="Ver métricas", command=ver_metricas, width=25).pack(pady=10)

# Lista
lista = tk.Listbox(ventana, width=60)
lista.pack(pady=20)

ventana.mainloop()
