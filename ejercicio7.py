import tkinter as tk
from tkinter import messagebox

def calcular():
    try:
        n = int(entrada_n.get())
        
        if n <= 0:
            messagebox.showerror("Error", "Ingrese un número positivo mayor que 0")
            return
        
        suma = 0
        secuencia = ""
        for i in range(1, n + 1):
            suma += i
            if i == 1:
                secuencia += str(i)
            else:
                secuencia += " + " + str(i)
        
        resultado = f"Secuencia: {secuencia} = {suma}"
        area_resultado.delete(1.0, tk.END)
        area_resultado.insert(tk.END, resultado)
        
        entrada_n.delete(0, tk.END)
        entrada_n.focus()
        
    except ValueError:
        messagebox.showerror("Error", "Ingrese un número entero válido")

def volver():
    ventana.destroy()

def ejecutar():
    global ventana, entrada_n, area_resultado
    
    ventana = tk.Tk()
    
    frame = tk.Frame(ventana)
    frame.grid(pady=20)
    
    lbl_instruccion = tk.Label(frame, text="Ingrese un número entero positivo:")
    lbl_instruccion.grid()
    
    entrada_n = tk.Entry(frame, width=20)
    entrada_n.grid(pady=10)
    
    boton_calcular = tk.Button(frame, text="Calcular Suma", command=calcular)
    boton_calcular.grid(pady=5)
    
    lbl_resultados = tk.Label(ventana, text="RESULTADO:")
    lbl_resultados.grid()
    
    area_resultado = tk.Text(ventana, width=50, height=5)
    area_resultado.grid(pady=10)
    
    boton_volver = tk.Button(ventana, text="Volver al Menú Principal", command=volver)
    boton_volver.grid(pady=10)
    
    entrada_n.focus()
    
    ventana.mainloop()