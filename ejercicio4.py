import tkinter as tk
from tkinter import messagebox

intentos = 0

def verificar():
    global intentos
    
    try:
        numero = int(entrada_numero.get())
        intentos += 1
        
        if numero < 10:
            resultado = f"Número correcto: {numero}\n"
            resultado += f"Cantidad de intentos: {intentos}"
            lbl_resultado.config(text=resultado)
            entrada_numero.config(state=tk.DISABLED)
            boton_verificar.config(state=tk.DISABLED)
            boton_reiniciar.config(state=tk.NORMAL)
        else:
            lbl_resultado.config(text=f"Error: {numero} no es menor que 10. Intente nuevamente")
            entrada_numero.delete(0, tk.END)
            entrada_numero.focus()
    except ValueError:
        messagebox.showerror("Error", "Ingrese un número entero válido")

def reiniciar():
    global intentos
    intentos = 0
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
    
    lbl_instruccion = tk.Label(frame, text="Ingrese un número entero menor que 10:")
    lbl_instruccion.grid()
    
    entrada_numero = tk.Entry(frame, width=20)
    entrada_numero.grid(pady=10)
    
    boton_verificar = tk.Button(frame, text="Verificar", command=verificar)
    boton_verificar.grid(pady=5)
    
    boton_reiniciar = tk.Button(frame, text="Reiniciar", command=reiniciar, state=tk.DISABLED)
    boton_reiniciar.grid(pady=5)
    
    lbl_resultado = tk.Label(ventana, text="")
    lbl_resultado.grid(pady=10)
    
    boton_volver = tk.Button(ventana, text="Volver al Menú Principal", command=volver)
    boton_volver.grid(pady=10)
    
    entrada_numero.focus()
    
    ventana.mainloop()