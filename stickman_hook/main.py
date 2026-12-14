import asyncio

import pygame

pygame.init()

import utils.constants as constants
import utils.audio as audio
from utils.game_state import GameState
from sprites.cloud import Cloud


async def main():
    clock = pygame.time.Clock()
    pygame.display.set_caption("Game")

    game_state = GameState()

    background_image = pygame.image.load("./assets/images/background1.png").convert()
    # Resize once during startup so the frame loop can draw it directly.
    background_image = pygame.transform.scale(
        background_image,
        (constants.VIRTUAL_WIDTH, constants.VIRTUAL_HEIGHT),
    )
    font = pygame.font.SysFont("Arial", 20)
    win_font = pygame.font.SysFont("Arial", 72, bold=True)
    win_subtitle_font = pygame.font.SysFont("Arial", 30)

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                game_state.paused = not game_state.paused
            if event.type == pygame.QUIT:
                running = False

        if not running:
            break

        if game_state.game_completed:
            game_state.displaysurface.fill((20, 28, 48))
            win_text = win_font.render("You Win!", True, (255, 255, 255))
            subtitle = win_subtitle_font.render(
                "You completed every level.", True, (190, 215, 255)
            )
            game_state.displaysurface.blit(
                win_text, win_text.get_rect(center=(constants.VIRTUAL_WIDTH // 2, 470))
            )
            game_state.displaysurface.blit(
                subtitle,
                subtitle.get_rect(center=(constants.VIRTUAL_WIDTH // 2, 560)),
            )
            pygame.display.flip()
            clock.tick(constants.FPS)
            await asyncio.sleep(0)
            continue

        game_state.virtual_screen.blit(background_image, (0, 0))
        #text_surface = font.render(
        #    f"FPS: {round(clock.get_fps())} Velocity: {game_state.player.vel}",
        #    True,
        #    (255, 255, 255),
        #)

        game_state.camera.update(game_state.player)

        for entity in game_state.all_sprites:
            if not game_state.paused:
                entity.update()

            if isinstance(entity, Cloud):
                position = game_state.camera.apply_parallax(entity.rect, entity.parallax)
            else:
                position = game_state.camera.apply(entity.rect)
            game_state.virtual_screen.blit(entity.surf, position)

        if game_state.level_transition_pending:
            game_state.level_loader.load_next_level()

        #game_state.displaysurface.blit(text_surface, (70, 70))

        if game_state.paused:
            audio.drawPause(game_state.virtual_screen, font)

        if game_state.menu:
            game_state.menu.update()
            game_state.menu.draw()

        pygame.display.flip()
        clock.tick(constants.FPS)
        await asyncio.sleep(0)

    pygame.quit()


asyncio.run(main())
