import sys
import pygame
from Utilities.buttons import SimpleButton




def settings_menu():
    selected = 0
    options = ["Player Speed", "Block Speed", "Player Color", "Block Color", "Back"]


buttons = [
    SimpleButton(t("new game"), font, WIDTH, HEIGHT, 1, new_game()),
    SimpleButton(t("load game"), font, WIDTH, HEIGHT, 2, load_game()),
    SimpleButton(t("settings"), font,WIDTH, HEIGHT, 3, open_settings()),
    SimpleButton(t("quit"), font, WIDTH, HEIGHT, 4, quit_game())
]
#==========================================================

settings = load_settings()

