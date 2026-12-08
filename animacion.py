# animacion.py
from Frame.Pacman_frame1 import Pacman
from Frame.Pacman_frame2 import Pacman2
from Frame.Pacman_frame3 import Pacman3
from Frame.Ghost_frame1 import Ghost
from Frame.Ghost_frame2 import Ghost2
from escenario import dibujar_escenario
import config


class ControladorAnimacion:
    def __init__(self, ventana, lienzo):
        self.ventana = ventana
        self.lienzo = lienzo
        self.paso = 0
        self.x = config.POSICION_INICIAL_X

        self.pacman_frames = [Pacman, Pacman2, Pacman3, Pacman2]
        self.ghost_frames = [Ghost, Ghost2]

    def actualizar(self):
        self.lienzo.delete("all")
        dibujar_escenario(self.lienzo)

        clase_pacman = self.pacman_frames[self.paso % len(self.pacman_frames)]
        clase_ghost = self.ghost_frames[self.paso % len(self.ghost_frames)]

        y = config.ALTURA_PERSONAJES_Y
        size = config.size_personajes
        sep = size * 1.5

        clase_pacman(self.x, y, color="yellow", size=size).dibuja(self.lienzo)
        clase_ghost(self.x - sep, y, color="red", size=size).dibuja(self.lienzo)
        clase_ghost(self.x - sep * 2, y, color="cyan", size=size).dibuja(self.lienzo)
        clase_ghost(self.x - sep * 3, y, color="pink", size=size).dibuja(self.lienzo)

        self.paso += 1
        self.x += config.VELOCIDAD
        if self.x > config.LIMITE_DERECHO_X:
            self.x = config.REINICIO_X

        self.ventana.after(config.RETARDO, self.actualizar)