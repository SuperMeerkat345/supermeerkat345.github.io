import json
import pygame

# utils
import utils.constants as constants
from utils.camera import Camera
from utils.cloud_manager import CloudManager

from sprites.platform import Platform
from sprites.bounce_pad import BouncePad
from sprites.swing import Swing
from sprites.player import Player
from sprites.finish_line import FinishLine

class LevelLoader:
    def __init__(self, game_state):
        self.game_state = game_state

    def load(self, path):
        try:
            with open(path, 'r') as level_file:
                level = json.load(level_file)
        except FileNotFoundError:
            print("The file was not found.")
            return False
        except json.JSONDecodeError:
            print("Failed to decode JSON. Check the file format.")
            return False

        self._load_data(level)
        return True

    def _load_data(self, level):
        # level id
        self.level_id = level["level_id"]

        # finish line
        self.game_state.finish_line = FinishLine(self.game_state, level["finish_line_pos"])

        # cloud manager
        self.game_state.cloud_manager = CloudManager(self.game_state, 5)

        # INIT PLAYER
        self.game_state.player = Player(
            self.game_state, # world reference 
            level["player_spawn"]["x"], # set x & y positions
            level["player_spawn"]["y"]
        )

        # init starting/respawn point
        self.game_state.start_pos = pygame.math.Vector2(level["player_spawn"]["x"], level["player_spawn"]["y"])

        # INIT CAMERA (why is this capitalized)
        self.game_state.camera = Camera(constants.VIRTUAL_WIDTH, constants.VIRTUAL_HEIGHT)

        for obj in level["objects"]:
            obj_type = obj["type"]

            if obj_type == "swing":
                swing = Swing(
                    self.game_state,
                    obj["x"],
                    obj["y"]
                )
            
            elif obj_type == "platform":
                platform = Platform(
                    self.game_state,
                    obj["x"],
                    obj["y"],
                    obj["width"],
                    obj["height"],
                    obj["rotation"]
                )

            elif obj_type == "bounce_pad":
                bounce_pad = BouncePad(
                    self.game_state,
                    obj["x"],
                    obj["y"],
                    obj["width"],
                    obj["height"],
                    obj["rotation"]
                )

        
    def unload(self):
        # kill all sprites
        # Iterate over a snapshot because kill() removes sprites from the group.
        for sprite in self.game_state.all_sprites.sprites():
            sprite.kill()

        # reset flags
        self.game_state.paused = False
        self.game_state.game_won = False
        self.game_state.level_transition_pending = False

        


    def load_next_level(self):
        next_level_path = f"./scenes/levels/level_{self.level_id + 1}.json"
        try:
            with open(next_level_path, "r") as level_file:
                next_level = json.load(level_file)
        except FileNotFoundError:
            self.game_state.game_completed = True
            return False
        except json.JSONDecodeError:
            print("Failed to decode JSON. Check the level format.")
            return False

        self.unload()
        self._load_data(next_level)
        return True
