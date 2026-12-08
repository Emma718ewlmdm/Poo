# main.py
from tkinter import Tk, Canvas
from animacion import ControladorAnimacion
import config


def main():
    ventana = Tk()
    ventana.title(config.TITULO_VENTANA)
    ventana.geometry(f"{config.ANCHO_VENTANA}x{config.ALTO_VENTANA}")

    lienzo = Canvas(
        ventana,
        width=config.ANCHO_VENTANA,
        height=config.ALTO_VENTANA,
        bg=config.COLOR_FONDO
    )
    lienzo.pack()

    animacion = ControladorAnimacion(ventana, lienzo)
    animacion.actualizar()

    ventana.mainloop()


if __name__ == "__main__":
    main()