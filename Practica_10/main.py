"""Punto de inicio del programa."""
import sys
from controlador import ejecutar
from vista import mostrar_ventana

if __name__ == '__main__':
    if '--sin-gui' in sys.argv:
        ejecutar()
    else:
        mostrar_ventana(ejecutar)
