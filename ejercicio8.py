import tkinter as tk
from tkinter import messagebox

numeros = []

def agregar():
    try:
        num = float(entrada_numero.get())
        if num == 0:
            mostrar_final()
            return
        
        numeros.append(num)
        suma = sum(numeros)
        lbl_suma_acumulada.config(text=f"Suma acumulada: {suma:.2f}")
        entrada_numero.delete(0, tk.END)
        entrada_numero.focus()
    except ValueError:
        messagebox.showerror("Error", "Ingrese un número válido")

def mostrar_final():
    if len(numeros) == 0:
        messagebox.showinfo("Error", "No se ingresaron números")
        return
    
    total = sum(numeros)
    resultado = "=== RESUMEN FINAL ===\n"
    resultado += f"Números ingresados: {numeros}\n"
    resultado += f"Cantidad de números: {len(numeros)}\n"
    resultado += f"Suma total: {total:.2f}"
    
    area_resultado.delete(1.0, tk.END)
    area_resultado.insert(tk.END, resultado)
    
    entrada_numero.config(state=tk.DISABLED)
    boton_agregar.config(state=tk.DISABLED)
    boton_reiniciar.config(state=tk.NORMAL)

def reiniciar():
    global numeros
    numeros = []
    entrada_numero.config(state=tk.NORMAL)
    entrada_numero.delete(0, tk.END)
    lbl_suma_acumulada.config(text="Suma acumulada: 0")
    area_resultado.delete(1.0, tk.END)
    boton_agregar.config(state=tk.NORMAL)
    boton_reiniciar.config(state=tk.DISABLED)
    entrada_numero.focus()

def volver():
    ventana.destroy()

def ejecutar():
    global ventana, entrada_numero, lbl_suma_acumulada, area_resultado, boton_agregar, boton_reiniciar
    
    ventana = tk.Tk()
    
    frame = tk.Frame(ventana)
    frame.grid(pady=20)
    
    lbl_instruccion = tk.Label(frame, text="Ingrese números (0 para terminar):")
    lbl_instruccion.grid()
    
    entrada_numero = tk.Entry(frame, width=20)
    entrada_numero.grid(pady=10)
    
    boton_agregar = tk.Button(frame, text="Ingresar", command=agregar)
    boton_agregar.grid(pady=5)
    
    boton_reiniciar = tk.Button(frame, text="Reiniciar", command=reiniciar, state=tk.DISABLED)
    boton_reiniciar.grid(pady=5)
    
    lbl_suma_acumulada = tk.Label(ventana, text="Suma acumulada: 0")
    lbl_suma_acumulada.grid(pady=5)
    
    lbl_resultados = tk.Label(ventana, text="RESULTADO FINAL:")
    lbl_resultados.grid()
    
    area_resultado = tk.Text(ventana, width=50, height=6)
    area_resultado.grid(pady=10)
    
    boton_volver = tk.Button(ventana, text="Volver al Menú Principal", command=volver)
    boton_volver.grid(pady=10)
    
    entrada_numero.focus()
    
    ventana.mainloop()