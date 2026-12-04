#Estrella.py

import math
from Basic.Punto import Punto


class Estrella(Punto):
    def __init__(self, x=0, y=0, l=0, color="black", puntas=5):
        super().__init__(x, y, color)
        self.setLado(l)
        self.puntas = puntas if puntas >= 3 else 5

    def setLado(self, l):
        if l > 0:
            self.__lado = l
        else:
            self.__lado = 0

    def getLado(self):
        return self.__lado

    def dibuja(self, lienzo):
        tam = self.getLado()
        if tam <= 0:
            return

        radio_ext = tam / 2
        radio_int = radio_ext * 0.45
        cx = self.getX() + radio_ext
        cy = self.getY() + radio_ext

        puntos = []
        total_vertices = self.puntas * 2
        for i in range(total_vertices):
            radio = radio_ext if i % 2 == 0 else radio_int
            angulo = -math.pi / 2 + (math.pi * i) / self.puntas
            px = cx + radio * math.cos(angulo)
            py = cy + radio * math.sin(angulo)
            puntos.extend([px, py])

        color_str = str(self.color)
        lienzo.create_polygon(
            puntos,
            outline=color_str,
            fill=color_str,
        )