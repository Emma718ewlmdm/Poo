#Cuadro.py

from Basic.Punto import Punto


class Cuadro(Punto):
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
        lienzo.create_rectangle(
            self.getX(),
            self.getY(),
            self.getX() + self.getLado(),
            self.getY() + self.getLado(),
            outline=self.color,
            fill=self.color,
        )
