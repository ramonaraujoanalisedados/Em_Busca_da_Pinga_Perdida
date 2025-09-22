import pygame as pg
from os import path

"""
Classe generica para criação de personagens..
"""
class Person(pg.sprite.Sprite):
    def __init__(self,width,height,color):
        self.width = width
        self.height = height
        self.color = color
        pg.sprite.Sprite.__init__(self)
        self.image = pg.Surface([self.width,self.height])
        self.image = pg.imagefill(self.color)
        self.rect = self.image.get_rect()

