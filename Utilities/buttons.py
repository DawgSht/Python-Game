import pygame

# Colors
WHITE = (255, 255, 255)
GRAY = (200, 200, 200)
DARKGREY = (100, 100, 100)
PURPLE = (255, 0, 255)
BLACK = (0, 0, 0)


class SimpleButton:
    def __init__(self, text, font, window_width, window_height, button_number, callback):
        self.id = button_number
        self.text = text
        self.font = font
        self.spacer = (window_height * 0.12)
        self.vspace = (window_height * 0.25)
        self.center = window_width // 2.75
        self.size = [window_width * 0.25, window_height * 0.06]
        self.rect = pygame.Rect(self.center, (self.spacer * self.id + self.vspace), self.size[0], self.size[1])
        self.color = GRAY
        self.callback = callback

    def update_position(self, window_width, window_height):
        self.spacer = ((window_height * 0.1) + (window_height * 0.05))
        self.center = window_width // 2
        self.size = [window_width * 0.5, window_height * 0.05]
        self.rect = pygame.Rect(self.center, (self.spacer * self.id + self.vspace), self.size[0], self.size[1])

    def draw(self, screen):
        pygame.draw.rect(screen, self.color, self.rect)
        pygame.draw.rect(screen, BLACK, self.rect, 2)  # Border
        text_surface = self.font.render(self.text, True, BLACK)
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


class VerticalScrollButton:
    def __init__(self, text, font, value, window_width, window_height, button_number):
        self.id = button_number
        self.text = text
        self.font = font
        self.spacer = (window_height * 0.05)
        self.vspace = (window_height * 0.1)
        self.center = window_width * 0.05
        self.value = value
        self.size = [window_width * 0.2, window_height * 0.06, window_width * 0.7, window_width*0.03] # x,y , x -> for bar
        self.label = pygame.Rect(self.center, (self.spacer * self.id + self.vspace), self.size[0], self.size[1])
        self.bar = pygame.Rect(self.center+self.size[0], (self.spacer * self.id + self.vspace), self.size[2], self.size[1])
        self.indicator = pygame.Rect(self.center+self.size[0]+((value/100)*(self.size[2]-self.size[3])),(self.spacer * self.id + self.vspace), self.size[3], self.size[1])
        self.color = GRAY

    def update_position(self, window_width, window_height):
        self.spacer = (window_height * 0.05)
        self.vspace = (window_height * 0.1)
        self.center = window_width * 0.1
        self.label = pygame.Rect(self.center, (self.spacer * self.id + self.vspace), self.size[0], self.size[1])
        self.bar = pygame.Rect(self.center + self.size[0], (self.spacer * self.id + self.vspace), self.size[2],self.size[1])

    def draw(self, screen):
        #draw label
        pygame.draw.rect(screen, self.color, self.label)
        pygame.draw.rect(screen, BLACK, self.label, 2)  # Border
        text_surface = self.font.render(self.text, True, BLACK)
        text_rect = text_surface.get_rect(center=self.label.center)

        #draw bar
        pygame.draw.rect(screen, self.color, self.bar)
        pygame.draw.rect(screen, BLACK, self.bar, 2)  # Border
        text_surface = self.font.render(self.text, True, BLACK)

        #draw indicator
        pygame.draw.rect(screen, PURPLE, self.indicator)
        pygame.draw.rect(screen, BLACK, self.indicator, 2)  # Border

        screen.blit(text_surface, text_rect)

    def reposition_indicator(self, x_position):
        self.value = round(((x_position - (self.center + self.size[0]))/ self.size[2])*100)
        self.indicator = pygame.Rect(self.center+self.size[0]+((self.value/100)*(self.size[2]-self.size[3])),(self.spacer * self.id + self.vspace), self.size[3], self.size[1])
        print(self.value)

    def handle_event(self, event):
        pressed_key = pygame.mouse.get_pressed()
        # Check if left mouse button is pressed down
        if pressed_key[0]:
            if self.bar.collidepoint(pygame.mouse.get_pos()):
                self.reposition_indicator(event.pos[0])
                self.color = PURPLE
            elif event.type == pygame.MOUSEMOTION:
                if self.label.collidepoint(event.pos):
                    self.color = DARKGREY
                else:
                 self.color = GRAY