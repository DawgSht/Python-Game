import pygame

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

def draw_text(text, x, y, font, window, center=True, color=(0, 0, 0)):
    label = font.render(text, True, color)
    if center:
        x -= label.get_width() // 2
        y -= label.get_height() // 2
    window.blit(label, (x, y))
