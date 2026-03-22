import tkinter as tk
from tkinter import messagebox

compras = []
total_vendido = 0

def calcular_descuento(mes, importe):
    mes = mes.lower()
    if mes == "octubre":
        return importe * 0.15
    elif mes == "diciembre":
        return importe * 0.20
    elif mes == "julio":
        return importe * 0.10
    else:
        return 0

def mes_valido(mes):
    meses_validos = ["enero", "febrero", "marzo", "abril", "mayo", "junio", 
                     "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"]
    return mes.lower() in meses_validos

def registrar():
    global total_vendido
    
    nombre = entrada_nombre.get()
    mes = entrada_mes.get()
    
    if not mes_valido(mes):
        messagebox.showerror("Error", "Mes incorrecto. Ingrese un mes válido")
        return
    
    try:
        importe = float(entrada_importe.get())
        
        if importe <= 0:
            messagebox.showerror("Error", "El importe debe ser mayor a 0")
            return
        
        descuento = calcular_descuento(mes, importe)
        total_final = importe - descuento
        
        compra = {
            "nombre": nombre,
            "mes": mes,
            "importe": importe,
            "descuento": descuento,
            "total": total_final
        }
        compras.append(compra)
        total_vendido += total_final
        
        resultado = f"Cliente: {nombre}\n"
        resultado += f"Mes: {mes}\n"
        resultado += f"Importe: {importe:.2f}\n"
        resultado += f"Descuento: {descuento:.2f}\n"
        resultado += f"Total a pagar: {total_final:.2f}\n"
        resultado += "-" * 35 + "\n"
        
        area_resultado.insert(tk.END, resultado)
        
        etiqueta_total.config(text=f"Total vendido hoy: {total_vendido:.2f}")
        
        entrada_nombre.delete(0, tk.END)
        entrada_mes.delete(0, tk.END)
        entrada_importe.delete(0, tk.END)
        entrada_nombre.focus()
        
    except ValueError:
        messagebox.showerror("Error", "Ingrese un importe válido (números)")

def mostrar_historial():
    if len(compras) == 0:
        messagebox.showinfo("Información", "No hay compras registradas")
        return
    
    ventana_historial = tk.Toplevel()
    ventana_historial.title("Historial de Compras")
    
    texto = tk.Text(ventana_historial, width=60, height=20)
    texto.grid(padx=10, pady=10)
    
    historial = "=== HISTORIAL DE COMPRAS ===\n\n"
    for i, c in enumerate(compras, 1):
        historial += f"{i}. {c['nombre']}\n"
        historial += f"   Mes: {c['mes']}\n"
        historial += f"   Importe original: {c['importe']:.2f}\n"
        historial += f"   Descuento: {c['descuento']:.2f}\n"
        historial += f"   Total pagado: {c['total']:.2f}\n\n"
    
    texto.insert(tk.END, historial)
    texto.config(state=tk.DISABLED)
    
    boton_cerrar = tk.Button(ventana_historial, text="Cerrar", command=ventana_historial.destroy)
    boton_cerrar.grid(pady=10)

def volver():
    ventana.destroy()

def ejecutar():
    global ventana, entrada_nombre, entrada_mes, entrada_importe, area_resultado, etiqueta_total
    
    ventana = tk.Tk()
    
    frame_datos = tk.Frame(ventana)
    frame_datos.grid(pady=10)
    
    lbl_nombre = tk.Label(frame_datos, text="Nombre:")
    lbl_nombre.grid(row=0, column=0, padx=5, pady=5)
    
    entrada_nombre = tk.Entry(frame_datos, width=30)
    entrada_nombre.grid(row=0, column=1, padx=5, pady=5)
    
    lbl_mes = tk.Label(frame_datos, text="Mes (debe estar escrito en minusculas):")
    lbl_mes.grid(row=1, column=0, padx=5, pady=5)
    
    entrada_mes = tk.Entry(frame_datos, width=30)
    entrada_mes.grid(row=1, column=1, padx=5, pady=5)
    
    lbl_importe = tk.Label(frame_datos, text="Importe:")
    lbl_importe.grid(row=2, column=0, padx=5, pady=5)
    
    entrada_importe = tk.Entry(frame_datos, width=30)
    entrada_importe.grid(row=2, column=1, padx=5, pady=5)
    
    boton_registrar = tk.Button(ventana, text="Registrar Compra", command=registrar)
    boton_registrar.grid(pady=5)
    
    boton_historial = tk.Button(ventana, text="Mostrar Historial", command=mostrar_historial)
    boton_historial.grid(pady=5)
    
    etiqueta_total = tk.Label(ventana, text="Total vendido hoy: 0.00", font=("Arial", 10, "bold"))
    etiqueta_total.grid(pady=5)
    
    lbl_resultados = tk.Label(ventana, text="RESULTADOS:")
    lbl_resultados.grid()
    
    area_resultado = tk.Text(ventana, width=70, height=15)
    area_resultado.grid(pady=5)
    
    boton_volver = tk.Button(ventana, text="Volver al Menú Principal", command=volver)
    boton_volver.grid(pady=10)
    
    entrada_nombre.focus()
    
    ventana.mainloop()