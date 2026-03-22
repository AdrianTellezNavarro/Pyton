import tkinter as tk
import ejercicio1
import ejercicio2
import ejercicio3
import ejercicio4
import ejercicio5
import ejercicio6
import ejercicio7
import ejercicio8
import ejercicio9
import ejercicio10

def abrir():
    ventana = tk.Tk()
    
    titulo = tk.Label(ventana, text="MENÚ PRINCIPAL", font=("Arial", 16, "bold"))
    titulo.grid(row=0, column=0, columnspan=2, pady=20)
    
    boton1 = tk.Button(ventana, text="Ejercicio 1", command=ejercicio1.ejecutar)
    boton1.grid(row=1, column=0, columnspan=2, pady=5)
    
    boton2 = tk.Button(ventana, text="Ejercicio 2", command=ejercicio2.ejecutar)
    boton2.grid(row=2, column=0, columnspan=2, pady=5)
    
    boton3 = tk.Button(ventana, text="Ejercicio 3", command=ejercicio3.ejecutar)
    boton3.grid(row=3, column=0, columnspan=2, pady=5)
    
    boton4 = tk.Button(ventana, text="Ejercicio 4", command=ejercicio4.ejecutar)
    boton4.grid(row=4, column=0, columnspan=2, pady=5)
    
    boton5 = tk.Button(ventana, text="Ejercicio 5", command=ejercicio5.ejecutar)
    boton5.grid(row=5, column=0, columnspan=2, pady=5)
    
    boton6 = tk.Button(ventana, text="Ejercicio 6", command=ejercicio6.ejecutar)
    boton6.grid(row=6, column=0, columnspan=2, pady=5)
    
    boton7 = tk.Button(ventana, text="Ejercicio 7", command=ejercicio7.ejecutar)
    boton7.grid(row=7, column=0, columnspan=2, pady=5)
    
    boton8 = tk.Button(ventana, text="Ejercicio 8", command=ejercicio8.ejecutar)
    boton8.grid(row=8, column=0, columnspan=2, pady=5)
    
    boton9 = tk.Button(ventana, text="Ejercicio 9", command=ejercicio9.ejecutar)
    boton9.grid(row=9, column=0, columnspan=2, pady=5)
    
    boton10 = tk.Button(ventana, text="Ejercicio 10", command=ejercicio10.ejecutar)
    boton10.grid(row=10, column=0, columnspan=2, pady=5)
    
    
    boton_salir = tk.Button(ventana, text="Salir", command=ventana.destroy)
    boton_salir.grid(row=11, column=0, columnspan=2, pady=20)
    
    ventana.mainloop()