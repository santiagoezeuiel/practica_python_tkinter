# main.py
# ============================================================
# Punto de entrada del programa
# Solo importa el controlador y lo arranca
# ============================================================

#Importamos el controlador de la pantalla principal
from controler.pantalla_principal import PantallaPrincipal


# Creamos el controlador de la ventana principal
app = PantallaPrincipal()

# Arrancar la aplicación
app.mostrar()