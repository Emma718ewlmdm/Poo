# Naranja.py

from Basic.Punto import Punto
from Basic.Circulo import Circulo

class naranja(Punto):
    def __init__(self, x=0, y=0, a=50, color="orange"):
        super().__init__(x, y, color)
        self.setAlto(a)

    def setAlto(self, a):
        if a > 0:
            self.__alto = a
        else:
            self.__alto = 50

    def getAlto(self):
        return self.__alto

    def dibuja(self, lienzo):
        # Cuerpo principal de la naranja usando Circulo
        cuerpo = Circulo(self.getX(), self.getY(), self.__alto, self.color)
        cuerpo.dibuja(lienzo)

        # Tallo en la parte superior
        top_y = self.getY() - (self.__alto // 2)
        lienzo.create_line(self.getX(), top_y,
                           self.getX(), top_y - (self.__alto // 5),
                           fill="brown", width=3)

        # Hoja pequeña al lado del tallo
        lienzo.create_oval(self.getX(), top_y - (self.__alto // 4),
                           self.getX() + (self.__alto // 3), top_y - (self.__alto // 10),
                           outline="darkgreen", fill="green")

