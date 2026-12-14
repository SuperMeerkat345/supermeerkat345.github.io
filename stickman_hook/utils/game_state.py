import pygame
import utils.constants as constants

from utils.level_loader import LevelLoader
from ui.menu import Menu

class GameState:
    def __init__(self):
        # app
        self.displaysurface = pygame.display.set_mode(
            (constants.VIRTUAL_WIDTH, constants.VIRTUAL_HEIGHT)
        )
        # Draw the game directly to the display instead of rendering to an
        # off-screen surface and copying/scaling it every frame.
        self.virtual_screen = self.displaysurface
        self.menu = None

        # groups
        self.all_sprites = pygame.sprite.Group()
        self.platforms = pygame.sprite.Group()
        self.swings = pygame.sprite.Group()

        # global flags
        self.paused = False
        self.game_won = False
        self.game_completed = False
        self.level_transition_pending = False

        # global level attributes 
        # start with none, they get init'd when the level loader loads a level
        self.player = None
        self.camera = None
        self.finish_line = None
        self.cloud_manager = None

        # for re-spawning (starting position)
        self.start_pos = pygame.math.Vector2(0, 0)

        # load it in now
        self.level_loader = LevelLoader(self)
        self.level_loader.load("./scenes/levels/level_1.json")
    
