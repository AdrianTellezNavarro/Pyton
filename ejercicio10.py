import tkinter as tk
from tkinter import messagebox

trabajadores = []

def calcular_pago(horas_normales, pago_hora, horas_extras, hijos):
    pago_normal = horas_normales * pago_hora
    pago_extra = horas_extras * (pago_hora * 1.5)
    bono_hijos = hijos * 0.5
    total = pago_normal + pago_extra + bono_hijos
    return pago_normal, pago_extra, bono_hijos, total

def registrar():
    nombre = entrada_nombre.get()
    
    try:
        horas_normales = float(entrada_horas_normales.get())
        pago_hora = float(entrada_pago_hora.get())
        horas_extras = float(entrada_horas_extras.get())
        hijos = int(entrada_hijos.get())
        
        if horas_normales < 0 or pago_hora < 0 or horas_extras < 0 or hijos < 0:
            messagebox.showerror("Error", "Los valores deben ser positivos")
            return
        
        pago_normal, pago_extra, bono_hijos, total = calcular_pago(horas_normales, pago_hora, horas_extras, hijos)
        
        trabajador = {
            "nombre": nombre,
            "horas_normales": horas_normales,
            "pago_hora": pago_hora,
            "horas_extras": horas_extras,
            "hijos": hijos,
            "pago_normal": pago_normal,
            "pago_extra": pago_extra,
            "bono_hijos": bono_hijos,
            "total": total
        }
        trabajadores.append(trabajador)
        
        resultado = f"Trabajador: {nombre}\n"
        resultado += f"Pago horas normales: {pago_normal:.2f}\n"
        resultado += f"Pago horas extras: {pago_extra:.2f}\n"
        resultado += f"Bonificación por hijos: {bono_hijos:.2f}\n"
        resultado += f"TOTAL A PAGAR: {total:.2f}\n"
        resultado += "-" * 40 + "\n"
        
        area_resultado.insert(tk.END, resultado)
        
        entrada_nombre.delete(0, tk.END)
        entrada_horas_normales.delete(0, tk.END)
        entrada_pago_hora.delete(0, tk.END)
        entrada_horas_extras.delete(0, tk.END)
        entrada_hijos.delete(0, tk.END)
        entrada_nombre.focus()
        
    except ValueError:
        messagebox.showerror("Error", "Ingrese valores numéricos válidos")

def mostrar_reporte():
    if len(trabajadores) == 0:
        messagebox.showinfo("Información", "No hay trabajadores registrados")
        return
    
    ventana_reporte = tk.Toplevel()
    ventana_reporte.title("Reporte de Pagos")
    
    texto = tk.Text(ventana_reporte, width=70, height=20)
    texto.pack(padx=10, pady=10)
    
    reporte = "=== REPORTE DE PAGOS ===\n\n"
    total_general = 0
    for i, t in enumerate(trabajadores, 1):
        reporte += f"{i}. {t['nombre']}\n"
        reporte += f"   Horas normales: {t['horas_normales']} x {t['pago_hora']:.2f} = {t['pago_normal']:.2f}\n"
        reporte += f"   Horas extras: {t['horas_extras']} x {t['pago_hora']*1.5:.2f} = {t['pago_extra']:.2f}\n"
        reporte += f"   Bonificación hijos: {t['hijos']} x 0.5 = {t['bono_hijos']:.2f}\n"
        reporte += f"   TOTAL: {t['total']:.2f}\n\n"
        total_general += t['total']
    
    reporte += f"TOTAL GENERAL PAGADO: {total_general:.2f}"
    
    texto.insert(tk.END, reporte)
    texto.config(state=tk.DISABLED)
    
    boton_cerrar = tk.Button(ventana_reporte, text="Cerrar", command=ventana_reporte.destroy)
    boton_cerrar.pack(pady=10)

def volver():
    ventana.destroy()

def ejecutar():
    global ventana, entrada_nombre, entrada_horas_normales, entrada_pago_hora, entrada_horas_extras, entrada_hijos, area_resultado
    
    ventana = tk.Tk()
    
    frame_datos = tk.Frame(ventana)
    frame_datos.pack(pady=10)
    
    lbl_nombre = tk.Label(frame_datos, text="Nombre:")
    lbl_nombre.grid(row=0, column=0, padx=5, pady=5)
    
    entrada_nombre = tk.Entry(frame_datos, width=30)
    entrada_nombre.grid(row=0, column=1, padx=5, pady=5)
    
    lbl_horas_normales = tk.Label(frame_datos, text="Horas normales:")
    lbl_horas_normales.grid(row=1, column=0, padx=5, pady=5)
    
    entrada_horas_normales = tk.Entry(frame_datos, width=30)
    entrada_horas_normales.grid(row=1, column=1, padx=5, pady=5)
    
    lbl_pago_hora = tk.Label(frame_datos, text="Pago por hora normal:")
    lbl_pago_hora.grid(row=2, column=0, padx=5, pady=5)
    
    entrada_pago_hora = tk.Entry(frame_datos, width=30)
    entrada_pago_hora.grid(row=2, column=1, padx=5, pady=5)
    
    lbl_horas_extras = tk.Label(frame_datos, text="Horas extras:")
    lbl_horas_extras.grid(row=3, column=0, padx=5, pady=5)
    
    entrada_horas_extras = tk.Entry(frame_datos, width=30)
    entrada_horas_extras.grid(row=3, column=1, padx=5, pady=5)
    
    lbl_hijos = tk.Label(frame_datos, text="Número de hijos:")
    lbl_hijos.grid(row=4, column=0, padx=5, pady=5)
    
    entrada_hijos = tk.Entry(frame_datos, width=30)
    entrada_hijos.grid(row=4, column=1, padx=5, pady=5)
    
    boton_registrar = tk.Button(ventana, text="Registrar Trabajador", command=registrar)
    boton_registrar.pack(pady=5)
    
    boton_reporte = tk.Button(ventana, text="Mostrar Reporte", command=mostrar_reporte)
    boton_reporte.pack(pady=5)
    
    lbl_resultados = tk.Label(ventana, text="RESULTADOS:")
    lbl_resultados.pack()
    
    area_resultado = tk.Text(ventana, width=80, height=12)
    area_resultado.pack(pady=5)
    
    boton_volver = tk.Button(ventana, text="Volver al Menú Principal", command=volver)
    boton_volver.pack(pady=10)
    
    entrada_nombre.focus()
    
    ventana.mainloop()