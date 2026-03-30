#Controlador de la pantalla principal del programa
#Importamos la librería de tkinter para crear la interfaz gráfica
import tkinter as tk

class PantallaPrincipal:
    
    def __init__(self):
        # 1- Creamos la ventana principal
        self.root = tk.Tk()
        #2- Configuramos la ventana principal
        self.root.title("Pantalla Principal") #Título de la ventana
        self.root.geometry("1000x600")#Tamaño de la ventana
        self.root.configure(bg="#1e1e2e")#Color de fondo de la ventana
        self.root.resizable(False, False)#No permite redimensionar la ventana
        self.root.state('zoomed')#Maximiza la ventana al iniciar
        
    def mostrar(self):
        #3- Mostramos la ventana principal
        self.root.mainloop()