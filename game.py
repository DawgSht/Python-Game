
pygame.init()

# Screen setup
WIDTH, HEIGHT = 500, 600
win = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Dodge the Falling Blocks")

# Fonts
font = pygame.font.SysFont(None, 40)
big_font = pygame.font.SysFont(None, 60)

def show_game_over():
    menu.draw_text("Game Over!", WIDTH // 2, HEIGHT // 2)
    pygame.display.update()
    pygame.time.delay(2000)

def draw_window(player_rect, block_rect):
    win.fill((255, 255, 255))
    pygame.draw.rect(win, [255,0,0], player_rect)
    pygame.draw.rect(win, [0,255,0], block_rect)
    pygame.display.update()

def main_game():
    clock = pygame.time.Clock()
    player_size = 50
    block_size = 50

    player_x = WIDTH // 2 - player_size // 2
    player_y = HEIGHT - player_size - 10
    block_x = random.randint(0, WIDTH - block_size)
    block_y = -block_size

    player_rect = pygame.Rect(player_x, player_y, player_size, player_size)
    block_rect = pygame.Rect(block_x, block_y, block_size, block_size)

    running = True
    while running:
        clock.tick(60)

        keys = pygame.key.get_pressed()
        settings = menu.loadSettings()
        if keys[pygame.K_LEFT] and player_rect.left > 0:
            player_rect.x -= settings["player_speed"]
        if keys[pygame.K_RIGHT] and player_rect.right < WIDTH:
            player_rect.x += settings["player_speed"]

        block_rect.y += settings["block_speed"]
        if block_rect.y > HEIGHT:
            block_rect.y = -block_size
            block_rect.x = random.randint(0, WIDTH - block_size)

        if player_rect.colliderect(block_rect):
            show_game_over()
            running = False

        draw_window(player_rect, block_rect)
