# falling_object.py
import pygame
import random
from settings import *

class FallingObject(pygame.sprite.Sprite):
    def __init__(self, current_fall_speed):
        super().__init__()
        self.color = random.choice([RED, GREEN, YELLOW, MAGENTA, CYAN, ORANGE])
        self.shape_type = random.choice(["square", "circle"]) # Could add more later!

        if self.shape_type == "square":
            self.image = pygame.Surface((OBJECT_SIZE, OBJECT_SIZE))
            self.image.fill(self.color)
        else: # circle
            self.image = pygame.Surface((OBJECT_SIZE * 2, OBJECT_SIZE * 2), pygame.SRCALPHA) # SRCALPHA for transparency
            pygame.draw.circle(self.image, self.color, (OBJECT_SIZE, OBJECT_SIZE), OBJECT_SIZE)

        self.rect = self.image.get_rect()
        self.rect.x = random.randrange(0, SCREEN_WIDTH - self.rect.width)
        self.rect.y = -self.rect.height # Start just above the screen
        self.fall_speed = current_fall_speed

    def update(self):
        self.rect.y += self.fall_speed

    def draw(self, screen):
        screen.blit(self.image, self.rect)
