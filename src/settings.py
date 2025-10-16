# settings.py

# Screen dimensions
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
CAPTION = "Shape Catcher"

# Colors (R, G, B)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
MAGENTA = (255, 0, 255)
CYAN = (0, 255, 255)
ORANGE = (255, 165, 0)

# Player settings
PLAYER_WIDTH = 100
PLAYER_HEIGHT = 20
PLAYER_SPEED = 7

# Falling Object settings
OBJECT_SIZE = 30 # For squares, circles radius
INITIAL_FALL_SPEED = 2
FALL_SPEED_INCREMENT_RATE = 0.1 # How much speed increases per update/interval
FALL_SPEED_INCREASE_INTERVAL_SECONDS = 30 # How often fall speed increases (in seconds)

OBJECT_SPAWN_RATE_SECONDS = 1.0 # Initial time between new object spawns (seconds)
OBJECT_SPAWN_RATE_DECREASE_PERCENT = 0.05 # 5% faster spawning
OBJECT_SPAWN_RATE_DECREASE_INTERVAL_SECONDS = 60 # How often spawn rate decreases

# Game rules
MAX_MISSED_OBJECTS = 3
INITIAL_SCORE = 0

# Fonts
FONT_SIZE_HEADER = 36
FONT_SIZE_BODY = 24

# Game states
GAME_STATE_MENU = 0
GAME_STATE_PLAYING = 1
GAME_STATE_GAME_OVER = 2
