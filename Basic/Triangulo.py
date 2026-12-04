#Triangulo.py
from Basic.Punto import Punto


class Triangulo(Punto):

    def __init__(self, x=0, y=0, ancho=10, alto=10, color="black", direccion="arriba"):
        super().__init__(x, y, color)
        self.setAncho(ancho)
        self.setAlto(alto)
        self.setDireccion(direccion)

    def setAncho(self, ancho):
        if ancho > 0:
            self.__ancho = ancho
        else:
            self.__ancho = 0

    def getAncho(self):
        return self.__ancho

    def setAlto(self, alto):
        if alto > 0:
            self.__alto = alto
        else:
            self.__alto = 0

    def getAlto(self):
        return self.__alto

    def setDireccion(self, direccion):
        direcciones_validas = ("arriba", "abajo", "izquierda", "derecha")
        if direccion in direcciones_validas:
            self.__direccion = direccion
        else:
            self.__direccion = "arriba"

    def getDireccion(self):
        return self.__direccion

    def dibuja(self, lienzo):
        x = self.getX()
        y = self.getY()
        ancho = self.__ancho
        alto = self.__alto
        if ancho <= 0 or alto <= 0:
            return

        if self.__direccion == "derecha":
            puntos = [
                x, y + alto / 2,
                x + ancho, y,
                x + ancho, y + alto,
            ]
        elif self.__direccion == "izquierda":
            puntos = [
                x + ancho, y + alto / 2,
                x, y,
                x, y + alto,
            ]
        elif self.__direccion == "abajo":
            puntos = [
                x + ancho / 2, y + alto,
                x, y,
                x + ancho, y,
            ]
        else:
            puntos = [
                x + ancho // 2, y,
                x + ancho, y + alto,
                x, y + alto,
            ]

        color_str = str(self.color)
        lienzo.create_polygon(
            puntos,
            outline=color_str,
            fill=color_str,
        )

    def __str__(self):
        return (
            "Centro: "
            + super().__str__()
            + "Ancho: "
            + str(self.__ancho)
            + " Alto: "
            + str(self.__alto)
            + " Direccion: "
            + str(self.__direccion)
        )