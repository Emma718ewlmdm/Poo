#Heart.py

from Basic.Punto import Punto
from Basic.Hexagono import Hexagono
from Basic.RGB import RGB


class Heart(Punto):
    def __init__(self, x=0, y=0, size=160, color="black", colors=None, color_fondo=None):
        super().__init__(x, y, color)
        self.__size = size if size > 0 else 0
        self.__color_fondo = color_fondo
        self._colors = colors if colors is not None else {
            0: color_fondo,               # Transparente / fondo
            1: RGB(25, 10, 12),           # Borde oscuro del corazón
            2: RGB(175, 16, 28),          # Rojo base / sombra
            3: RGB(225, 28, 42),          # Rojo principal de Minecraft
            4: RGB(255, 130, 138),        # Brillo / reflejo superior izquierdo
        }

    def setSize(self, size):
        self.__size = size if size > 0 else 0

    def getSize(self):
        return self.__size

    def dibuja(self, lienzo):
        if self.__size <= 0:
            return


        mtz = [
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 1, 1, 1, 1, 0, 0, 0, 0, 1, 1, 1, 1, 0, 0],
            [0, 1, 4, 4, 3, 3, 1, 0, 0, 1, 3, 3, 3, 2, 1, 0],
            [1, 4, 4, 3, 3, 3, 3, 1, 1, 3, 3, 3, 3, 2, 2, 1],
            [1, 4, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 2, 2, 2, 1],
            [1, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 2, 2, 2, 2, 1],
            [1, 3, 3, 3, 3, 3, 3, 3, 3, 3, 2, 2, 2, 2, 2, 1],
            [1, 3, 3, 3, 3, 3, 3, 3, 3, 2, 2, 2, 2, 2, 1, 0],
            [0, 1, 3, 3, 3, 3, 3, 3, 2, 2, 2, 2, 2, 1, 0, 0],
            [0, 0, 1, 3, 3, 3, 3, 2, 2, 2, 2, 1, 1, 0, 0, 0],
            [0, 0, 0, 1, 3, 3, 2, 2, 2, 2, 1, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 1, 3, 2, 2, 2, 1, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 1, 2, 2, 1, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        ]

        paso = self.__size // 16
        if paso <= 0:
            return


        radio_hex = paso * 0.58

        for i in range(16):
            for j in range(16):
                valor = mtz[i][j]
                color_celda = self._colors.get(valor, self.color)
                if color_celda is None:
                    continue

                px = self.getX() + (j * paso) + (paso * 0.5) - radio_hex
                py = self.getY() + (i * paso) + (paso * 0.5) - radio_hex

                Hexagono(px, py, radio_hex, str(color_celda)).dibuja(lienzo)