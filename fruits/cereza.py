from Basic.Punto import Punto
from Basic.Circulo import Circulo


class cereza(Punto):
    def __init__(self, x=0, y=0, a=100, color="red"):
        super().__init__(x, y, color)
        self.setAlto(a)

    def setAlto(self, a):
        if a > 0:
            self.__alto = a
        else:
            self.__alto = 100

    def getAlto(self):
        return self.__alto

    def dibuja(self, lienzo):
        # Ejemplo: puedes reutilizar tus propias clases (composición)
        # Radio proporcional al alto de la cereza
        radio = self.__alto // 3

        # Tallo (línea desde arriba hacia el centro de la fruta)
        lienzo.create_line(self.getX() + radio, self.getY() - self.__alto // 2,
                           self.getX(), self.getY(),
                           fill="green", width=2)

        # Fruta usando tu clase Circulo
        fruta = Circulo(self.getX(), self.getY(), radio, self.color)
        fruta.dibuja(lienzo)
