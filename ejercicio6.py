import tkinter as tk
from tkinter import messagebox

intentos = []
incorrectos = 0

def validar_rango(numero):
    return 0 < numero < 20

def verificar():
    global incorrectos
    
    try:
        numero = int(entrada_numero.get())
        intentos.append(numero)
        
        if validar_rango(numero):
            resultado = f"Número válido: {numero}\n"
            resultado += f"Total de intentos: {len(intentos)}\n"
            resultado += f"Intentos incorrectos: {incorrectos}\n"
            lbl_resultado.config(text=resultado)
            entrada_numero.config(state=tk.DISABLED)
            boton_verificar.config(state=tk.DISABLED)
            boton_reiniciar.config(state=tk.NORMAL)
        else:
            incorrectos += 1
            lbl_resultado.config(text=f"Error: {numero} no está en (0,20). Intente nuevamente")
            entrada_numero.delete(0, tk.END)
            entrada_numero.focus()
    except ValueError:
        messagebox.showerror("Error", "Ingrese un número entero válido")

def mostrar_historial():
    if len(intentos) == 0:
        messagebox.showinfo("Información", "No hay intentos registrados")
        return
    
    ventana_historial = tk.Toplevel()
    ventana_historial.title("Historial de Intentos")
    
    texto = tk.Text(ventana_historial, width=40, height=15)
    texto.pack(padx=10, pady=10)
    
    historial = "=== NÚMEROS INGRESADOS ===\n\n"
    for i, num in enumerate(intentos, 1):
        valido = "VÁLIDO" if validar_rango(num) else "INCORRECTO"
        historial += f"{i}. {num} - {valido}\n"
    
    texto.insert(tk.END, historial)
    texto.config(state=tk.DISABLED)
    
    boton_cerrar = tk.Button(ventana_historial, text="Cerrar", command=ventana_historial.destroy)
    boton_cerrar.pack(pady=10)

def reiniciar():
    global intentos, incorrectos
    intentos = []
    incorrectos = 0
    entrada_numero.config(state=tk.NORMAL)
    entrada_numero.delete(0, tk.END)
    lbl_resultado.config(text="")
    boton_verificar.config(state=tk.NORMAL)
    boton_reiniciar.config(state=tk.DISABLED)
    entrada_numero.focus()

def volver():
    ventana.destroy()

def ejecutar():
    global ventana, entrada_numero, lbl_resultado, boton_verificar, boton_reiniciar
    
    ventana = tk.Tk()
    
    frame = tk.Frame(ventana)
    frame.grid(pady=20)
    
    lbl_instruccion = tk.Label(frame, text="Ingrese un número entero en el rango (0,20):")
    lbl_instruccion.grid()
    
    entrada_numero = tk.Entry(frame, width=20)
    entrada_numero.grid(pady=10)
    
    boton_verificar = tk.Button(frame, text="Verificar", command=verificar)
    boton_verificar.grid(pady=5)
    
    boton_historial = tk.Button(frame, text="Ver Historial", command=mostrar_historial)
    boton_historial.grid(pady=5)
    
    boton_reiniciar = tk.Button(frame, text="Reiniciar", command=reiniciar, state=tk.DISABLED)
    boton_reiniciar.grid(pady=5)
    
    lbl_resultado = tk.Label(ventana, text="")
    lbl_resultado.grid(pady=10)
    
    boton_volver = tk.Button(ventana, text="Volver al Menú Principal", command=volver)
    boton_volver.grid(pady=10)
    
    entrada_numero.focus()
    
    ventana.mainloop()