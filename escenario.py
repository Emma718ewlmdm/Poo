# escenario.py
from Basic.Hexagono import Hexagono
from Basic.Estrella import Estrella
from Basic.PacmanGeom import PacmanGeom
from Basic.WordPacman import WordPacman
from fruits.cereza import cereza
from fruits.naranja import naranja


def dibujar_escenario(lienzo):
    # Vidas / Pacman inferiores
    PacmanGeom(100, 550, 60, "yellow").dibuja(lienzo)
    PacmanGeom(150, 550, 60, "yellow").dibuja(lienzo)
    PacmanGeom(200, 550, 60, "yellow").dibuja(lienzo)

    # Título
    WordPacman(500, 85, 140, "yellow", "black").dibuja(lienzo)

    # Decoración derecha
    Estrella(850, 50, 100, "yellow", 5).dibuja(lienzo)
    Estrella(950, 50, 50, "blue", 5).dibuja(lienzo)
    Estrella(950, 100, 50, "red", 5).dibuja(lienzo)
    Hexagono(1000, 100, 25, "cyan").dibuja(lienzo)
    Hexagono(1000, 50, 25, "pink").dibuja(lienzo)

    # Decoración izquierda
    Estrella(350, 50, 100, "yellow", 5).dibuja(lienzo)
    Estrella(300, 50, 50, "blue", 5).dibuja(lienzo)
    Estrella(300, 100, 50, "red", 5).dibuja(lienzo)
    Hexagono(250, 100, 25, "cyan").dibuja(lienzo)
    Hexagono(250, 50, 25, "pink").dibuja(lienzo)

    # Ítems bonus (frutas)
    cereza(1180, 600, 60, "red").dibuja(lienzo)
    naranja(1250, 600, 50, "orange").dibuja(lienzo)