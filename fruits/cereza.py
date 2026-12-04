from Basic.Punto import Punto
from Basic.RGB import RGB

class cereza(Punto):
    def __init__(self, x=0,y=0, a=100,color=RGB(0,0,0)):
        super().__init__(x,y,color)
        self.setAlto(a)

    def setAlto(self, a):
        self.__alto = a

    def getAlto(self):
        return self.__alto


