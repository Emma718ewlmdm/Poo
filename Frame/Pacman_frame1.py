#Pacman_frame1.py

from Basic.Punto import Punto
from Basic.Cuadro import Cuadro
from Basic.RGB import RGB


class Pacman(Punto):
    def __init__(self, x=0, y=0, size=100, color=RGB(0, 0, 0)):
        super().__init__(x, y, color)
        self.__SIZE = size

    def getSize(self):
        return self.__SIZE

    def dibuja(self, lienzo):
        mtz = [
            [0, 0, 0, 0, 1, 1, 1, 1, 0, 0, 0, 0],
            [0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0],
            [0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0],
            [0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0],
            [1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0],
            [1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0],
            [1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0],
            [1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0],
            [1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0],
            [0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0],
            [0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0],
            [0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0],
            [0, 0, 0, 0, 1, 1, 1, 1, 0, 0, 0, 0],
        ]

        filas = len(mtz)        # 13
        columnas = len(mtz[0])  # 12

        lado = self.__SIZE // filas

        ghost = [0]*filas
        for i in range(filas):
            ghost[i]=[0]*columnas

        for i in range(filas):
            for j in range(columnas):
                if mtz[i][j] == 0:
                    ghost[i][j] = Cuadro(
                        self.getX() + (j * lado),
                        self.getY() + (i * lado),
                        lado,
                        "black",
                    )
                elif mtz[i][j] == 1:
                    ghost[i][j] = Cuadro(
                        self.getX() + (j * lado),
                        self.getY() + (i * lado),
                        lado,
                        self.color,
                    )

        for i in range(filas):
            for j in range(columnas):
                ghost[i][j].dibuja(lienzo)