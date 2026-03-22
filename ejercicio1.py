import tkinter as tk
from tkinter import messagebox

trabajadores = []

def calcular_aumento(sueldo):
    if sueldo < 4000:
        return sueldo * 0.15  # 15%
    elif sueldo <= 7000:
        return sueldo * 0.10  # 10%
    else:
        return sueldo * 0.08  # 8%

def registrar():
    nombre = entrada_nombre.get()
    
    try:
        sueldo = float(entrada_sueldo.get())
        
        if sueldo <= 0:
            messagebox.showerror("Error", "El sueldo debe ser mayor a 0")
            return
        
        aumento = calcular_aumento(sueldo)
        nuevo_sueldo = sueldo + aumento
        
        trabajador = {
            "nombre": nombre,
            "sueldo_original": sueldo,
            "nuevo_sueldo": nuevo_sueldo
        }
        trabajadores.append(trabajador)
        
        resultado = f"Trabajador: {nombre}\n"
        resultado += f"Sueldo original: {sueldo:.2f}\n"
        resultado += f"Aumento: {aumento:.2f}\n"
        resultado += f"Nuevo sueldo: {nuevo_sueldo:.2f}\n"
        resultado += "-" * 35 + "\n"
        
        area_resultado.insert(tk.END, resultado)
        
        entrada_nombre.delete(0, tk.END)
        entrada_sueldo.delete(0, tk.END)
        entrada_nombre.focus()
        
    except ValueError:
        messagebox.showerror("Error", "Ingrese un sueldo válido (números)")

def mostrar_historial():
    if len(trabajadores) == 0:
        messagebox.showinfo("Información", "No hay trabajadores registrados")
        return
    
    ventana_historial = tk.Toplevel()
    
    texto = tk.Text(ventana_historial, width=50, height=20)
    texto.grid(padx=10, pady=10)
    
    historial = "=== HISTORIAL DE TRABAJADORES ===\n\n"
    for i, t in enumerate(trabajadores, 1):
        historial += f"{i}. {t['nombre']}\n"
        historial += f"   Sueldo original: {t['sueldo_original']:.2f}\n"
        historial += f"   Nuevo sueldo: {t['nuevo_sueldo']:.2f}\n\n"
    
    texto.insert(tk.END, historial)
    texto.config(state=tk.DISABLED)
    
    boton_cerrar = tk.Button(ventana_historial, text="Cerrar", command=ventana_historial.destroy)
    boton_cerrar.grid(pady=10)

def volver():
    ventana.destroy()

def ejecutar():
    global ventana, entrada_nombre, entrada_sueldo, area_resultado
    
    ventana = tk.Tk()
    
    
    frame_datos = tk.Frame(ventana)
    frame_datos.grid(pady=10)
    
    lbl_nombre = tk.Label(frame_datos, text="Nombre:")
    lbl_nombre.grid(row=0, column=0, padx=5, pady=5)
    entrada_nombre = tk.Entry(frame_datos, width=30)
    entrada_nombre.grid(row=0, column=1, padx=5, pady=5)
    
    lbl_sueldo = tk.Label(frame_datos, text="Sueldo básico :")
    lbl_sueldo.grid(row=1, column=0, padx=5, pady=5)
    entrada_sueldo = tk.Entry(frame_datos, width=30)
    entrada_sueldo.grid(row=1, column=1, padx=5, pady=5)
    
    boton_registrar = tk.Button(ventana, text="Registrar Trabajador", command=registrar)
    boton_registrar.grid(pady=5)
    
    boton_historial = tk.Button(ventana, text="Mostrar Historial", command=mostrar_historial)
    boton_historial.grid(pady=5)
    
    lbl_resultados = tk.Label(ventana, text="RESULTADOS:")
    lbl_resultados.grid()
    
    area_resultado = tk.Text(ventana, width=60, height=12)
    area_resultado.grid(pady=5)
    
    boton_volver = tk.Button(ventana, text="Volver al Menú Principal", command=volver)
    boton_volver.grid(pady=10)
    
    entrada_nombre.focus()
    
    ventana.mainloop()