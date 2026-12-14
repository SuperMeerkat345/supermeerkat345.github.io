import pygame
import utils.constants as constants

def drawPause(surface, font):
    pygame.draw.rect(surface, (128, 128, 128, 150), [0,0,constants.VIRTUAL_WIDTH, constants.VIRTUAL_HEIGHT])
    surface.blit(font.render('PAUSE', True, 'red'), (constants.WIDTH/2-15, 160))
    return surface

def play(filename):
    if pygame.mixer.get_init() is None:
        pygame.mixer.init(frequency=16000)
    pygame.mixer.Sound(filename).play()

