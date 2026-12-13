from pathlib import Path

import pygame

def load_img(filename, size):
    path = Path(__file__).resolve().parent / filename
    img = pygame.image.load(str(path)).convert_alpha()
    return pygame.transform.scale(img, size)