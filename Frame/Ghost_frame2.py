from Basic.Punto import Punto
from Basic.Cuadro import Cuadro
from Basic.RGB import RGB


class Ghost2(Punto):
    def __init__(self, x=0, y=0, size=100, color=RGB(0, 0, 0)):
        super().__init__(x, y, color)
        self.__SIZE = size

    def getSize(self):
        return self.__SIZE

    def dibuja(self, lienzo):
        mtz = [
            [0, 0, 0, 0, 0, 1, 1, 1, 1, 0, 0, 0, 0, 0],
            [0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0],
            [0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0],
            [0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0],
            [0, 1, 1, 1, 2, 2, 1, 1, 1, 1, 2, 2, 1, 0],
            [0, 1, 1, 2, 2, 2, 2, 1, 1, 2, 2, 2, 2, 1],
            [1, 1, 1, 2, 2, 3, 3, 1, 1, 2, 2, 3, 3, 1],
            [1, 1, 1, 2, 2, 3, 3, 1, 1, 2, 2, 3, 3, 1],
            [1, 1, 1, 1, 2, 2, 1, 1, 1, 1, 2, 2, 1, 1],
            [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
            [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
            [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
            [1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1],
            [1, 0, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 0, 1],
        ]

        lado = self.__SIZE // 14

        ghost = [0] * 14
        for i in range(14):
            ghost[i] = [0] * 14

        for i in range(14):
            for j in range(14):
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
                elif mtz[i][j] == 2:
                    ghost[i][j] = Cuadro(
                        self.getX() + (j * lado),
                        self.getY() + (i * lado),
                        lado,
                        "white",
                    )
                elif mtz[i][j] == 3:
                    ghost[i][j] = Cuadro(
                        self.getX() + (j * lado),
                        self.getY() + (i * lado),
                        lado,
                        "blue",
                    )

        for i in range(14):
            for j in range(14):
                ghost[i][j].dibuja(lienzo)
