import os
import pygame
pygame.init()

SCREEN_SIZE = pygame.display.set_mode((1280, 720))

MHeight = 5000
MWidth = 10000

TILE_SIZE = 25
MAP_SIZE = MHeight, MWidth

OBJECT_SIZE = 20

SAVE_DIR = os.path.join(os.path.dirname(__file__), "saves")