#PacmanGeom.py
import math
from Basic.Punto import Punto
from Basic.Hexagono import Hexagono
from Basic.Pentagono import Pentagono
from Basic.Triangulo import Triangulo


class PacmanGeom(Punto):
    def __init__(self, x=0, y=0, l=120, color="yellow"):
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
        x = self.getX()
        y = self.getY()
        l = self.getLado()
        if l <= 0:
            return

        c = str(self.color)

#Cuerpo
        r_hex = l * 0.45
        cx = x + r_hex
        cy = y + r_hex
        Hexagono(x, y, r_hex, c).dibuja(lienzo)

#ojo
        l_ojo = l * 0.085
        radio_ojo = l_ojo / (2 * math.sin(math.pi / 5))
        px_ojo = cx + r_hex * 0.12 - radio_ojo
        py_ojo = cy - r_hex * 0.56 - radio_ojo
        Pentagono(px_ojo, py_ojo, l_ojo, "black").dibuja(lienzo)

#boca
        ancho_boca = r_hex * 1.15
        alto_boca = r_hex * 1.65
        x_boca = cx - r_hex * 0.05
        y_boca = cy - alto_boca / 2
        Triangulo(x_boca, y_boca, ancho_boca, alto_boca, "black", direccion="derecha").dibuja(lienzo)