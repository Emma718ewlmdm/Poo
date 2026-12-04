#Semicirculo.py
from Basic.Punto import Punto


class Semicirculo(Punto):
    def __init__(self, x=0, y=0, l=40, color="yellow", orientacion="derecha"):
        super().__init__(x, y, color)
        self.setLado(l)
        self.setOrientacion(orientacion)

    def setLado(self, l):
        self.__lado = l if l > 0 else 0

    def getLado(self):
        return self.__lado

    def setOrientacion(self, orientacion):
        validas = ("derecha", "izquierda", "arriba", "abajo")
        self.__orientacion = orientacion if orientacion in validas else "derecha"

    def getOrientacion(self):
        return self.__orientacion

    def dibuja(self, lienzo):
        x = self.getX()
        y = self.getY()
        l = self.__lado
        if l <= 0:
            return


        x1 = x
        y1 = y
        x2 = x + l
        y2 = y + l

        if self.__orientacion == "derecha":
            start, extent = -90, 180
        elif self.__orientacion == "izquierda":
            start, extent = 90, 180
        elif self.__orientacion == "arriba":
            start, extent = 0, 180
        else:
            start, extent = 180, 180

        c = str(self.color)
        lienzo.create_arc(
            x1, y1, x2, y2,
            start=start,
            extent=extent,
            style="pieslice",
            outline=c,
            fill=c,
        )