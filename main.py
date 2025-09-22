import pygame as pg
from pygame.locals import *

class Game:
    def __init__(self):
        self.running = True
        self.display_surf = None
        self.size = self.weight, self.height = 640, 400

    def on_init(self):
        pg.init()
        self.display_surf = pg.display.set_mode(self.size, pg.HWSURFACE | pg.DOUBLEBUF)
        self.running = True

    def on_event(self,event):
        if event.type == pg.QUIT:
            self.running = False

    def on_loop(self):
        pass

    def on_render(self):
        pass

    def on_cleanup(self):
        pg.exit()

    def on_execute(self):
        if self.on_init() == False:
            self.running = False
    
        while( self.running ):
            for event in pg.event.get():
                self.on_event(event)
            self.on_loop()
            self.on_render()
        self.on_cleanup()


if __name__ == "__main__":
    TheGame = Game()
    TheGame.on_execute()