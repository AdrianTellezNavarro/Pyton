import tkinter as tk
from tkinter import messagebox

visitantes = []
total_recaudado = 0

def calcular_descuento(edad):
    if edad < 10:
        return 0.25
    elif edad <= 17:
        return 0.10
    else:
        return 0.00

def registrar():
    global total_recaudado
    
    nombre = entrada_nombre.get()
    
    try:
        edad = int(entrada_edad.get())
        juegos = int(entrada_juegos.get())
        
        if edad < 0:
            messagebox.showerror("Error", "Edad no válida")
            return
        if juegos < 0:
            messagebox.showerror("Error", "Cantidad de juegos no válida")
            return
        
        costo_por_juego = 50
        total_sin_descuento = juegos * costo_por_juego
        descuento = calcular_descuento(edad)
        descuento_aplicado = total_sin_descuento * descuento
        total_a_pagar = total_sin_descuento - descuento_aplicado
        
        visitante = {
            "nombre": nombre,
            "edad": edad,
            "juegos": juegos,
            "total": total_a_pagar
        }
        visitantes.append(visitante)
        total_recaudado += total_a_pagar
        
        resultado = f"Visitante: {nombre}\n"
        resultado += f"Edad: {edad} años\n"
        resultado += f"Juegos utilizados: {juegos}\n"
        resultado += f"Total sin descuento: {total_sin_descuento:.2f}\n"
        resultado += f"Descuento: {descuento*100:.0f}% ( {descuento_aplicado:.2f})\n"
        resultado += f"TOTAL A PAGAR: {total_a_pagar:.2f}\n"
        resultado += "-" * 40 + "\n"
        
        area_resultado.insert(tk.END, resultado)
        
        etiqueta_total.config(text=f"Total recaudado: {total_recaudado:.2f}")
        
        entrada_nombre.delete(0, tk.END)
        entrada_edad.delete(0, tk.END)
        entrada_juegos.delete(0, tk.END)
        entrada_nombre.focus()
        
    except ValueError:
        messagebox.showerror("Error", "Ingrese valores numéricos válidos")

def mostrar_historial():
    if len(visitantes) == 0:
        messagebox.showinfo("Información", "No hay visitantes registrados")
        return
    
    ventana_historial = tk.Toplevel()
    
    texto = tk.Text(ventana_historial, width=60, height=20)
    texto.grid(padx=10, pady=10)
    
    historial = "=== HISTORIAL DE VISITANTES ===\n\n"
    for i, v in enumerate(visitantes, 1):
        historial += f"{i}. {v['nombre']} - {v['edad']} años\n"
        historial += f"   Juegos: {v['juegos']} | Total pagado: {v['total']:.2f}\n\n"
    
    texto.insert(tk.END, historial)
    texto.config(state=tk.DISABLED)
    
    boton_cerrar = tk.Button(ventana_historial, text="Cerrar", command=ventana_historial.destroy)
    boton_cerrar.grid(pady=10)

def volver():
    ventana.destroy()

def ejecutar():
    global ventana, entrada_nombre, entrada_edad, entrada_juegos, area_resultado, etiqueta_total
    
    ventana = tk.Tk()
    
    frame_datos = tk.Frame(ventana)
    frame_datos.grid(pady=10)
    
    lbl_nombre = tk.Label(frame_datos, text="Nombre:")
    lbl_nombre.grid(row=0, column=0, padx=5, pady=5)
    
    entrada_nombre = tk.Entry(frame_datos, width=30)
    entrada_nombre.grid(row=0, column=1, padx=5, pady=5)
    
    lbl_edad = tk.Label(frame_datos, text="Edad:")
    lbl_edad.grid(row=1, column=0, padx=5, pady=5)
    
    entrada_edad = tk.Entry(frame_datos, width=30)
    entrada_edad.grid(row=1, column=1, padx=5, pady=5)
    
    lbl_juegos = tk.Label(frame_datos, text="Cantidad de juegos:")
    lbl_juegos.grid(row=2, column=0, padx=5, pady=5)
    
    entrada_juegos = tk.Entry(frame_datos, width=30)
    entrada_juegos.grid(row=2, column=1, padx=5, pady=5)
    
    boton_registrar = tk.Button(ventana, text="Registrar Visitante", command=registrar)
    boton_registrar.grid(pady=5)
    
    boton_historial = tk.Button(ventana, text="Mostrar Historial", command=mostrar_historial)
    boton_historial.grid(pady=5)
    
    etiqueta_total = tk.Label(ventana, text="Total recaudado: 0.00")
    etiqueta_total.grid(pady=5)
    
    lbl_resultados = tk.Label(ventana, text="RESULTADOS:")
    lbl_resultados.grid()
    
    area_resultado = tk.Text(ventana, width=70, height=15)
    area_resultado.grid(pady=5)
    
    boton_volver = tk.Button(ventana, text="Volver al Menú Principal", command=volver)
    boton_volver.grid(pady=10)
    
    entrada_nombre.focus()
    
    ventana.mainloop()