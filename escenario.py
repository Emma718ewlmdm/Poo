# escenario.py
from Basic.Hexagono import Hexagono
from Basic.Pentagono import Pentagono
from Basic.Estrella import Estrella
from Basic.PacmanGeom import PacmanGeom
from Basic.PacName import PacName
from fruits.cereza import cereza
from fruits.naranja import naranja


def dibujar_escenario(lienzo):
    # Vidas / Pacman inferiores
    PacmanGeom(100, 550, 60, "yellow").dibuja(lienzo)
    PacmanGeom(150, 550, 60, "yellow").dibuja(lienzo)
    PacmanGeom(200, 550, 60, "yellow").dibuja(lienzo)

  
#Lado derecho
    Estrella(900, 50, 100, "yellow", 5).dibuja(lienzo)
    Estrella(990, 50, 50, "blue", 5).dibuja(lienzo)
    Estrella(990, 100, 50, "red", 5).dibuja(lienzo)
    Hexagono(1050, 100, 25, "cyan").dibuja(lienzo)
    Hexagono(1050, 50, 25, "pink").dibuja(lienzo)
    Pentagono(950,10,15,"yellow").dibuja(lienzo)
    Pentagono(960,150,15,"yellow").dibuja(lienzo)
#Lado derecho pared
    """
    Hexagono(1180,5,45,"yellow").dibuja(lienzo)
    Hexagono(1180,85,45,"yellow").dibuja(lienzo)
    Hexagono(1180,410,45,"yellow").dibuja(lienzo)
    Hexagono(1180,490,45,"yellow").dibuja(lienzo)
    """

#titulo
    PacName(475,45,400,"yellow").dibuja(lienzo)

#Lado izquierdo

    Estrella(350, 50, 100, "yellow", 5).dibuja(lienzo)
    Estrella(300, 50, 50, "blue", 5).dibuja(lienzo)
    Estrella(300, 100, 50, "red", 5).dibuja(lienzo)
    Hexagono(250, 100, 25, "cyan").dibuja(lienzo)
    Hexagono(250, 50, 25, "pink").dibuja(lienzo)
    Pentagono(350,10,15,"yellow").dibuja(lienzo)
    Pentagono(360,150,15,"yellow").dibuja(lienzo)
    """
#Lado izquierdo pared
    Hexagono(5,5,45,"yellow").dibuja(lienzo)
    Hexagono(5,85,45,"yellow").dibuja(lienzo)
    Hexagono(5,410,45,"yellow").dibuja(lienzo)
    Hexagono(5,490,45,"yellow").dibuja(lienzo)
    """
 # Ítems bonus (frutas)
    cereza(1180, 600, 60, "red").dibuja(lienzo)
    naranja(1250, 600, 50, "orange").dibuja(lienzo)
