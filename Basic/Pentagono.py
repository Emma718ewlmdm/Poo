#Pentagono.py

import math
from Basic.Punto import Punto


class Pentagono(Punto):
    def __init__(self, x=0, y=0, l=0, color="black"):
        super().__init__(x, y, color)
        self.setLado(l)

    def setLado(self, l):
        if l > 0:
            self.__lado = l
        else:
            self.__lado = 0

    def getLado(self):
        return self.__lado

    def dibuja(self, lienzo):
        lado = self.getLado()
        if lado <= 0:
            return

        radio = lado / (2 * math.sin(math.pi / 5))
        cx = self.getX() + radio
        cy = self.getY() + radio

        puntos = []
        for i in range(5):
            angulo = -math.pi / 2 + (2 * math.pi * i) / 5
            px = cx + radio * math.cos(angulo)
            py = cy + radio * math.sin(angulo)
            puntos.extend([px, py])

        color_str = str(self.color)
        lienzo.create_polygon(
            puntos,
            outline=color_str,
            fill=color_str,
        )