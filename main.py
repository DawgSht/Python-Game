import pygame
import sys

#import utilities
from Utilities.buttons import *
from Utilities.language import *
from Utilities.settings_utils import *
from Utilities.display_utils import *


#get the Settings from file (-> if not there load standard configuration)
settings = load_settings()
print(settings)

#Setup language translations
current_language = settings["language"]
def t(key):
    return translations[current_language].get(key, key)

#Setup pygame
WIDTH, HEIGHT = settings["resolution"][0], settings["resolution"][1]
window = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption(t("title"))

#Setup Background
main_menu_background = pygame.image.load("Assets/Backgrounds/main_menu.png").convert()

# Fonts
pygame.font.init()
font = pygame.font.SysFont("Arial", round(WIDTH*0.025), False, False)
big_font = pygame.font.SysFont("Arial", round(WIDTH*0.04), False, False)

'''=============================================================='''
#Setup button functions
def quit_game():
    save_settings(settings)
    pygame.quit()
    sys.exit()


def new_game():
    print("starting a new game")
    # TODO: add routine tat creates a savefile -> completly new run


def load_game():
    print("loading a gamefile")
    #TODO: add routine that loads a preexisting savefile -> all progress needs to be saved


def open_settings():
    print("open settings menu")
    #TODO: create file with all menues and implenment a settings menu in there
    #settings_menu()
'''=============================================================='''


buttons = [
    VerticalScrollButton(t("master volume"), font, 100, WIDTH, HEIGHT, 0),
    SimpleButton(t("new game"), font, WIDTH, HEIGHT, 1, new_game),
    SimpleButton(t("load game"), font, WIDTH, HEIGHT, 2, load_game),
    SimpleButton(t("settings"), font, WIDTH, HEIGHT, 3, open_settings),
    SimpleButton(t("quit"), font, WIDTH, HEIGHT, 4, quit_game)
]

# Run the full loop
def start_menu():
    while True:
        window.fill((0, 255, 0))
        draw_non_tiled_background(window, main_menu_background, WIDTH, HEIGHT)

        for b in buttons:
            b.draw(window)
        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            for b in buttons:
                b.handle_event(event)

        pygame.display.flip()


start_menu()