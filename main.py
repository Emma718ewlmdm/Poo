# main.py
from tkinter import *
from Basic.Punto import Punto
from Frame.Pacman_frame1 import Pacman
from Frame.Pacman_frame2 import Pacman2
from Frame.Pacman_frame3 import Pacman3
from Frame.Ghost_frame1 import Ghost
from Frame.Ghost_frame2 import Ghost2
from Basic.Pentagono import Pentagono
from Basic.Hexagono import Hexagono
from Basic.Estrella import Estrella
from Basic.PacmanGeom import PacmanGeom
from Basic.RGB import RGB
from Basic.Semicirculo import Semicirculo
from Basic.WordPacman import WordPacman
from Basic.Heart import Heart


ventana = Tk()
ventana.title(" ***  Figuras *** ")
ventana.geometry("1900x850")

lienzo = Canvas(ventana, width=1900, height=850, bg="black")
lienzo.pack()


# Secuencias de fotogramas (las clases, sin crear todavía)
PACMAN_FRAMES = [Pacman, Pacman2, Pacman3, Pacman2]  # abre y cierra la boca
GHOST_FRAMES_RED = [Ghost, Ghost2]                       # mueve los "pies"
GHOST_FRAMES_BLUE = [Ghost, Ghost2]
GHOST_FRAMES_PINK = [Ghost, Ghost2]

paso = 0   # número de fotograma actual
x = 0      # posición horizontal de Pacman
VELOCIDAD = 10   # píxeles que avanza por fotograma
RETARDO = 65    # milisegundos entre fotogramas


def animar():
    global paso, x

    lienzo.delete("all")  # borra el fotograma anterior

    Punto(100,250,"white").dibuja(lienzo)
    Punto(115, 250, "white").dibuja(lienzo)
    Punto(130, 250, "white").dibuja(lienzo)
    Punto(145, 250, "white").dibuja(lienzo)
    Heart(160, 240, 20).dibuja(lienzo)
    Punto(175, 250, "white").dibuja(lienzo)
    Punto(190, 250, "white").dibuja(lienzo)
    Punto(205, 250, "white").dibuja(lienzo)
    Punto(220, 250, "white").dibuja(lienzo)
    Heart(235, 240, 20).dibuja(lienzo)
    Punto(250, 250, "white").dibuja(lienzo)
    Punto(265, 250, "white").dibuja(lienzo)
    Punto(280, 250, "white").dibuja(lienzo)
    Punto(295, 250, "white").dibuja(lienzo)
    Heart(310, 240, 20).dibuja(lienzo)
    Punto(325, 250, "white").dibuja(lienzo)
    Punto(340, 250, "white").dibuja(lienzo)
    Punto(355, 250, "white").dibuja(lienzo)
    Punto(370, 250, "white").dibuja(lienzo)
    Heart(385, 240, 20).dibuja(lienzo)
    PacmanGeom(50, 45, 140, "yellow").dibuja(lienzo)
    PacmanGeom(1080, 50, 60, "yellow").dibuja(lienzo)
    PacmanGeom(1080, 100, 60, "yellow").dibuja(lienzo)
    WordPacman(500, 85, 140, "yellow", "black").dibuja(lienzo)
    Estrella(850, 50, 100, "yellow", 5).dibuja(lienzo)
    Estrella(950, 50, 50, "blue", 5).dibuja(lienzo)
    Estrella(950, 100, 50, "red", 5).dibuja(lienzo)
    Hexagono(1000,100,25,"cyan").dibuja(lienzo)
    Hexagono(1000,50,25,"pink").dibuja(lienzo)
    Estrella(350, 50, 100, "yellow", 5).dibuja(lienzo)
    Estrella(300, 50, 50, "blue", 5).dibuja(lienzo)
    Estrella(300, 100, 50, "red", 5).dibuja(lienzo)
    Hexagono(250, 100, 25, "cyan").dibuja(lienzo)
    Hexagono(250, 50, 25, "pink").dibuja(lienzo)
    #Heart(500, 240, 300).dibuja(lienzo)

    ClasePacman = PACMAN_FRAMES[paso % len(PACMAN_FRAMES)]
    ClaseGhostRed = GHOST_FRAMES_RED[paso % len(GHOST_FRAMES_RED)]
    ClaseGhostBlue = GHOST_FRAMES_BLUE[paso % len(GHOST_FRAMES_BLUE)]
    ClaseGhostPink = GHOST_FRAMES_PINK[paso % len(GHOST_FRAMES_PINK)]

    ClasePacman(x, 200, color="yellow").dibuja(lienzo)
    ClaseGhostRed(x - 150, 200, color="red").dibuja(lienzo)  # el fantasma lo persigue
    ClaseGhostBlue(x - 300, 200, color="cyan").dibuja(lienzo)
    ClaseGhostPink(x - 450, 200, color="pink").dibuja(lienzo)

    paso += 1
    x += VELOCIDAD
    if x > 1580:   # al salir por la derecha, vuelve a empezar
        x = -100

    ventana.after(RETARDO, animar)  # programa el siguiente fotograma


animar()
ventana.mainloop()