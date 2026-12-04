#WordPacman
import math
from Basic.Punto import Punto
from Basic.Semicirculo import Semicirculo
from Basic.Hexagono import Hexagono
from Basic.Pentagono import Pentagono


class WordPacman(Punto):
    def __init__(self, x=0, y=0, l=120, color="yellow", color_acento="black"):
        super().__init__(x, y, color)
        self.setLado(l)
        self.__color_acento = color_acento

    def setLado(self, l):
        self.__lado = l if l > 0 else 0

    def getLado(self):
        return self.__lado

    def getColorAcento(self):
        return self.__color_acento

    def setColorAcento(self, color_acento):
        self.__color_acento = color_acento

    def _barra(self, lienzo, x1, y1, x2, y2, grosor, color):
        lienzo.create_line(
            x1, y1, x2, y2,
            width=max(1, grosor),
            fill=color,
            capstyle="butt",
        )

    def dibuja(self, lienzo):
        x0 = self.getX()
        y0 = self.getY()
        l = self.getLado()
        if l <= 0:
            return

        c = str(self.color)
        acento = str(self.__color_acento)


        alto_letra = l * 0.45
        ancho_letra = l * 0.30
        paso_x = l * 0.36
        grosor = max(2, l * 0.065)


        px = x0
        self._barra(lienzo, px + grosor * 0.5, y0, px + grosor * 0.5, y0 + alto_letra, grosor, c)
        diam_p = alto_letra * 0.52
        Semicirculo(
            px + grosor * 0.4,
            y0,
            diam_p,
            c,
            orientacion="derecha",
        ).dibuja(lienzo)


        ax = x0 + paso_x
        centro_ax = ax + ancho_letra * 0.5
        self._barra(lienzo, ax + grosor * 0.4, y0 + alto_letra, centro_ax, y0, grosor, c)
        self._barra(lienzo, ax + ancho_letra - grosor * 0.4, y0 + alto_letra, centro_ax, y0, grosor, c)
        y_travesano = y0 + alto_letra * 0.58
        self._barra(
            lienzo,
            ax + ancho_letra * 0.22,
            y_travesano,
            ax + ancho_letra * 0.78,
            y_travesano,
            grosor * 0.85,
            c,
        )


        cx_letra = x0 + paso_x * 2
        Semicirculo(cx_letra, y0, alto_letra, c, orientacion="izquierda").dibuja(lienzo)
        r_hueco = alto_letra * 0.26
        Hexagono(
            cx_letra + grosor * 0.55,
            y0 + alto_letra * 0.5 - r_hueco,
            r_hueco,
            acento,
        ).dibuja(lienzo)


        mx = x0 + paso_x * 3
        self._barra(lienzo, mx + grosor * 0.4, y0, mx + grosor * 0.4, y0 + alto_letra, grosor, c)
        self._barra(lienzo, mx + ancho_letra - grosor * 0.4, y0, mx + ancho_letra - grosor * 0.4, y0 + alto_letra, grosor, c)
        self._barra(lienzo, mx + grosor * 0.4, y0, mx + ancho_letra * 0.5, y0 + alto_letra * 0.55, grosor * 0.85, c)
        self._barra(lienzo, mx + ancho_letra - grosor * 0.4, y0, mx + ancho_letra * 0.5, y0 + alto_letra * 0.55, grosor * 0.85, c)


        a2x = x0 + paso_x * 4
        centro_a2 = a2x + ancho_letra * 0.5
        self._barra(lienzo, a2x + grosor * 0.4, y0 + alto_letra, centro_a2, y0, grosor, c)
        self._barra(lienzo, a2x + ancho_letra - grosor * 0.4, y0 + alto_letra, centro_a2, y0, grosor, c)
        self._barra(
            lienzo,
            a2x + ancho_letra * 0.22,
            y0 + alto_letra * 0.58,
            a2x + ancho_letra * 0.78,
            y0 + alto_letra * 0.58,
            grosor * 0.85,
            c,
        )
        l_pent = l * 0.035
        r_pent = l_pent / (2 * math.sin(math.pi / 5))
        Pentagono(
            centro_a2 - r_pent,
            y0 + alto_letra * 0.30 - r_pent,
            l_pent,
            acento,
        ).dibuja(lienzo)


        nx = x0 + paso_x * 5
        self._barra(lienzo, nx + grosor * 0.4, y0, nx + grosor * 0.4, y0 + alto_letra, grosor, c)
        self._barra(lienzo, nx + ancho_letra - grosor * 0.4, y0, nx + ancho_letra - grosor * 0.4, y0 + alto_letra, grosor, c)
        self._barra(
            lienzo,
            nx + grosor * 0.4,
            y0,
            nx + ancho_letra - grosor * 0.4,
            y0 + alto_letra,
            grosor * 0.85,
            c,
        )