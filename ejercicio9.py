import tkinter as tk
from tkinter import messagebox

numeros = []
suma_total = 0

def agregar():
    global suma_total
    
    try:
        num = float(entrada_numero.get())
        
        numeros.append(num)
        suma_total += num
        
        lbl_suma_parcial.config(text=f"Suma parcial: {suma_total:.2f}")
        
        if suma_total > 100:
            resultado = "=== PROCESO DETENIDO ===\n"
            resultado += f"Números ingresados: {numeros}\n"
            resultado += f"Cantidad de números: {len(numeros)}\n"
            resultado += f"Suma final: {suma_total:.2f}"
            area_resultado.delete(1.0, tk.END)
            area_resultado.insert(tk.END, resultado)
            entrada_numero.config(state=tk.DISABLED)
            boton_agregar.config(state=tk.DISABLED)
            boton_reiniciar.config(state=tk.NORMAL)
        else:
            entrada_numero.delete(0, tk.END)
            entrada_numero.focus()
            
    except ValueError:
        messagebox.showerror("Error", "Ingrese un número válido")

def reiniciar():
    global numeros, suma_total
    numeros = []
    suma_total = 0
    entrada_numero.config(state=tk.NORMAL)
    entrada_numero.delete(0, tk.END)
    lbl_suma_parcial.config(text="Suma parcial: 0")
    area_resultado.delete(1.0, tk.END)
    boton_agregar.config(state=tk.NORMAL)
    boton_reiniciar.config(state=tk.DISABLED)
    entrada_numero.focus()

def volver():
    ventana.destroy()

def ejecutar():
    global ventana, entrada_numero, lbl_suma_parcial, area_resultado, boton_agregar, boton_reiniciar
    
    ventana = tk.Tk()
    
    frame = tk.Frame(ventana)
    frame.grid(pady=20)
    
    lbl_instruccion = tk.Label(frame, text="Ingrese números (la suma se detiene cuando supere 100):")
    lbl_instruccion.grid()
    
    entrada_numero = tk.Entry(frame, width=20)
    entrada_numero.grid(pady=10)
    
    boton_agregar = tk.Button(frame, text="Agregar Número", command=agregar)
    boton_agregar.grid(pady=5)
    
    boton_reiniciar = tk.Button(frame, text="Reiniciar", command=reiniciar, state=tk.DISABLED)
    boton_reiniciar.grid(pady=5)
    
    lbl_suma_parcial = tk.Label(ventana, text="Suma parcial: 0")
    lbl_suma_parcial.grid(pady=5)
    
    lbl_resultados = tk.Label(ventana, text="RESULTADO FINAL:")
    lbl_resultados.grid()
    
    area_resultado = tk.Text(ventana, width=50, height=6)
    area_resultado.grid(pady=10)
    
    boton_volver = tk.Button(ventana, text="Volver al Menú Principal", command=volver)
    boton_volver.grid(pady=10)
    
    entrada_numero.focus()
    
    ventana.mainloop()