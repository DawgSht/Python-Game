import os
import json
import sys
import pygame
from language import translations

# Colors
WHITE = (255, 255, 255)
GRAY = (200, 200, 200)
DARKGREY = (100, 100, 100)
BLACK = (0, 0, 0)

current_language = "en"

def t(key):
    return translations[current_language].get(key, key)


def draw_tiled_background(surface, tile, window_width, window_height):
    tile_width, tile_height = tile.get_size()

    # Scale factor — keep pixel art crisp
    scale_x = max(1, window_width // tile_width)
    scale_y = max(1, window_height // tile_height)
    scale = min(scale_x, scale_y)

    scaled_tile = pygame.transform.scale(tile, (tile_width * scale, tile_height * scale))
    sw, sh = scaled_tile.get_size()

    # Tile across screen
    for y in range(0, window_height, sh):
        for x in range(0, window_width, sw):
            surface.blit(scaled_tile, (x, y))

def draw_non_tiled_background(surface, bg_image, window_width, window_height):
    scaled_bg = pygame.transform.scale(bg_image, (window_width, window_height))
    surface.blit(scaled_bg, (0, 0))

# Button class
class Button:
    def __init__(self, text, window_width, window_height, button_number, callback):
        self.id = button_number
        self.text = text
        self.spacer = (window_height*0.12)
        self.vspace = (window_height*0.25)
        self.center = window_width // 2.75
        self.size = [window_width*0.25, window_height*0.06]
        self.rect = pygame.Rect(self.center,(self.spacer*self.id+self.vspace), self.size[0], self.size[1])
        self.color = GRAY
        self.callback = callback

    def update_position(self,window_width, window_height):
        self.spacer = ((window_height * 0.1) + (window_height * 0.05))
        self.center = window_width // 2
        self.size = [window_width * 0.5, window_height * 0.05]
        self.rect = pygame.Rect(self.center,(self.spacer*self.id+self.vspace), self.size[0], self.size[1])

    def draw(self, screen):
        pygame.draw.rect(screen, self.color, self.rect)
        pygame.draw.rect(screen, BLACK, self.rect, 2)  # Border
        text_surface = font.render(self.text, True, BLACK)
        text_rect = text_surface.get_rect(center=self.rect.center)
        screen.blit(text_surface, text_rect)

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.rect.collidepoint(event.pos):
                self.callback()
        elif event.type == pygame.MOUSEMOTION:
            if self.rect.collidepoint(event.pos):
                self.color = DARKGREY
            else:
                self.color = GRAY



# ============================================================
# ===========   Load and Save Functions        ===============
# ============================================================
SETTINGS_FILE = "settings.json"
DEFAULT_SETTINGS = {
  "resolution": [640, 480],
  "windowType": 0,
  "masterVolume": 100,
  "soundEffectVolume": 100,
  "musicVolume": 100,
  "player_color": [50, 150, 255],
  "block_color": [255, 50, 50]
}

def load_settings():
    if not os.path.exists(SETTINGS_FILE):
        with open(SETTINGS_FILE, "w") as f:
            json.dump(DEFAULT_SETTINGS, f, indent=4)
        return DEFAULT_SETTINGS.copy()
    else:
        with open(SETTINGS_FILE, "r") as f:
            return json.load(f)

def save_settings(settings_file):
    with open(settings_file, "w") as f:
        json.dump(settings_file, f, indent=4)

def quit_game():
    save_settings(settings)
    pygame.quit()
    sys.exit()
    
def new_game():
    print("starting a new game")
    #TODO: add routine tat creates a savefile -> completly new run
    
def load_game():
    print("loading a gamefile")
    #TODO: add routine that loads a preexisting savefile -> all progress needs to be saved

def open_settings():
    settings_menu()
# ============================================================



# ============================================================
# ===========        Defining the window       ===============
# ============================================================
# Screen setup
settings = load_settings()
WIDTH, HEIGHT = settings["resolution"][0], settings["resolution"][1]
window = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption(t("title"))

# Fonts
pygame.font.init()
font = pygame.font.SysFont("Arial", round(WIDTH*0.025), False, False)
big_font = pygame.font.SysFont("Arial", round(WIDTH*0.04), False, False)

# Background
tile_image = pygame.image.load("Assets/Backgrounds/main_menu.png").convert()


buttons = [
    Button(t("new game"), WIDTH, HEIGHT, 1, new_game()),
    Button(t("load game"),  WIDTH, HEIGHT, 2, load_game),
    Button(t("settings"), WIDTH, HEIGHT, 3, open_settings),
    Button(t("quit"), WIDTH, HEIGHT, 4, quit_game)
]
#==========================================================


def settings_menu():
    selected = 0
    options = ["Player Speed", "Block Speed", "Player Color", "Block Color", "Back"]
    while True:
        window.fill((255, 255, 255))
        draw_text("Settings", WIDTH // 2, 60)

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                save_settings(settings)
                pygame.quit()
                sys.exit()






settings = load_settings()

def draw_text(text, x, y, center=True, color=(0, 0, 0)):
    label = font.render(text, True, color)
    if center:
        x -= label.get_width() // 2
        y -= label.get_height() // 2
    window.blit(label, (x, y))

def main_menu():
    while True:
        window.fill((0, 255, 0))
        draw_non_tiled_background(window, tile_image, WIDTH, HEIGHT)

        for b in buttons:
            b.draw(window)
        '''
        draw_text("Main Menu", WIDTH // 2, 100)
        draw_text("1. Start Game", WIDTH // 2, 200)
        draw_text("2. Settings", WIDTH // 2, 260)
        draw_text("3. Quit", WIDTH // 2, 320)
        pygame.display.update()
        '''

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            for b in buttons:
                b.handle_event(event)

        pygame.display.flip()