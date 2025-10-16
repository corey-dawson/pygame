# game.py
import pygame
import random
from settings import *
from player import Player
from falling_object import FallingObject

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption(CAPTION)
        self.clock = pygame.time.Clock()
        self.font_header = pygame.font.Font(None, FONT_SIZE_HEADER)
        self.font_body = pygame.font.Font(None, FONT_SIZE_BODY)

        self.game_state = GAME_STATE_PLAYING # Start directly in playing for simplicity for now
        self.reset_game()

    def reset_game(self):
        self.player = Player()
        self.falling_objects = pygame.sprite.Group() # Group to hold all falling objects
        self.all_sprites = pygame.sprite.Group() # Group for all drawable sprites
        self.all_sprites.add(self.player)

        self.score = INITIAL_SCORE
        self.missed_objects = 0
        self.current_fall_speed = INITIAL_FALL_SPEED
        self.object_spawn_rate = OBJECT_SPAWN_RATE_SECONDS # Time in seconds between spawns

        self.last_object_spawn_time = pygame.time.get_ticks() # Milliseconds since pygame.init()
        self.last_fall_speed_increase_time = pygame.time.get_ticks()
        self.last_spawn_rate_decrease_time = pygame.time.get_ticks()

    def handle_input(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False # Signal to quit the game

            if self.game_state == GAME_STATE_GAME_OVER:
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_r: # Press 'R' to restart
                        self.reset_game()
                        self.game_state = GAME_STATE_PLAYING
                    elif event.key == pygame.K_q: # Press 'Q' to quit
                        return False
            # Add Menu input handling here if we implemented GAME_STATE_MENU

        return True # Continue playing

    def update(self):
        if self.game_state == GAME_STATE_PLAYING:
            self.player.update()
            self.falling_objects.update() # Update all falling objects

            self._manage_object_spawning()
            self._manage_difficulty_increase()
            self._check_collisions()
            self._check_offscreen_objects()

            if self.missed_objects >= MAX_MISSED_OBJECTS:
                self.game_state = GAME_STATE_GAME_OVER

        # Nothing specific to update in GAME_STATE_MENU or GAME_STATE_GAME_OVER currently
        # beyond input handling.

    def _manage_object_spawning(self):
        now = pygame.time.get_ticks()
        # Spawn new object if enough time has passed
        if now - self.last_object_spawn_time > (self.object_spawn_rate * 1000): # Convert seconds to milliseconds
            new_object = FallingObject(self.current_fall_speed)
            self.falling_objects.add(new_object)
            self.all_sprites.add(new_object) # Add to all sprites for drawing
            self.last_object_spawn_time = now

    def _manage_difficulty_increase(self):
        now = pygame.time.get_ticks()

        # Increase fall speed
        if now - self.last_fall_speed_increase_time > (FALL_SPEED_INCREASE_INTERVAL_SECONDS * 1000):
            self.current_fall_speed += FALL_SPEED_INCREMENT_RATE
            # Update existing objects' fall speed if desired (optional)
            for obj in self.falling_objects:
                obj.fall_speed = self.current_fall_speed
            self.last_fall_speed_increase_time = now

        # Decrease spawn rate (make objects appear faster)
        if now - self.last_spawn_rate_decrease_time > (OBJECT_SPAWN_RATE_DECREASE_INTERVAL_SECONDS * 1000):
            self.object_spawn_rate *= (1 - OBJECT_SPAWN_RATE_DECREASE_PERCENT)
            if self.object_spawn_rate < 0.2: # Prevent it from becoming ridiculously fast
                self.object_spawn_rate = 0.2
            self.last_spawn_rate_decrease_time = now

    def _check_collisions(self):
        # Check for collisions between falling objects and the player
        # sprite.spritecollide(sprite1, group, dokill)
        # dokill=True removes the collided sprites from the group
        hits = pygame.sprite.spritecollide(self.player, self.falling_objects, True)
        for hit in hits:
            self.score += 1
            self.all_sprites.remove(hit) # Also remove from all_sprites group

    def _check_offscreen_objects(self):
        # Remove objects that fall off the bottom of the screen
        for obj in self.falling_objects.copy(): # Iterate over a copy to safely remove items
            if obj.rect.top > SCREEN_HEIGHT:
                self.falling_objects.remove(obj)
                self.all_sprites.remove(obj)
                self.missed_objects += 1

    def draw(self):
        self.screen.fill(BLACK) # Clear the screen each frame

        self.all_sprites.draw(self.screen) # Draw all sprites in their groups

        self._draw_text(f"Score: {self.score}", FONT_SIZE_BODY, WHITE, 10, 10)
        self._draw_text(f"Missed: {self.missed_objects}/{MAX_MISSED_OBJECTS}", FONT_SIZE_BODY, WHITE, 10, 40)

        if self.game_state == GAME_STATE_GAME_OVER:
            self._draw_game_over_screen()

        pygame.display.flip() # Update the full display Surface to the screen

    def _draw_text(self, text, size, color, x, y):
        font = pygame.font.Font(None, size)
        text_surface = font.render(text, True, color)
        text_rect = text_surface.get_rect()
        text_rect.topleft = (x, y)
        self.screen.blit(text_surface, text_rect)

    def _draw_game_over_screen(self):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180)) # Semi-transparent black overlay
        self.screen.blit(overlay, (0, 0))

        game_over_text = self.font_header.render("GAME OVER", True, RED)
        game_over_rect = game_over_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 50))
        self.screen.blit(game_over_text, game_over_rect)

        final_score_text = self.font_body.render(f"Final Score: {self.score}", True, WHITE)
        final_score_rect = final_score_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        self.screen.blit(final_score_text, final_score_rect)

        restart_text = self.font_body.render("Press 'R' to Restart or 'Q' to Quit", True, WHITE)
        restart_rect = restart_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 50))
        self.screen.blit(restart_text, restart_rect)

    def run(self):
        running = True
        while running:
            running = self.handle_input()
            self.update()
            self.draw()
            self.clock.tick(60) # Limit frame rate to 60 FPS

        pygame.quit()
