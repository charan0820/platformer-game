import pygame
import sys
from game import Game

pygame.init()

SCREEN_WIDTH, SCREEN_HEIGHT = 640, 480
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Ninja Fury")

# Load background
background = pygame.image.load("data/images/background.png")
background = pygame.transform.scale(background, (SCREEN_WIDTH, SCREEN_HEIGHT))

# Load music
pygame.mixer.music.load("data/music.wav")
pygame.mixer.music.play(-1)

# Custom pixel-style font
FONT_LARGE = pygame.font.Font("data/fonts/PixelPurl.ttf", 100)
FONT_MEDIUM = pygame.font.Font("data/fonts/Broken Console Bold.ttf", 36)

YELLOW = (255, 221, 0)
LIGHT_YELLOW = (255, 240, 100)
BROWN = (139, 69, 19)

clock = pygame.time.Clock()
FPS = 60

def draw_text_with_border(text, font, color, border_color, center_pos):
    base = font.render(text, True, color)
    border = font.render(text, True, border_color)
    x, y = center_pos
    rect = base.get_rect(center=center_pos)

    # Draw black border in 8 directions
    for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1),
                   (-1, -1), (-1, 1), (1, -1), (1, 1)]:
        screen.blit(border, border.get_rect(center=(x + dx, y + dy)))

    # Draw main colored text
    screen.blit(base, rect)

    return rect  # Return for hover detection

def main_menu():
    title_color = (13, 59, 76)        # #0d3b4c
    option_color = (27, 122, 159)     # #1b7a9f
    hover_color = (77, 172, 209)      # lighter variant
    border_color = (0, 0, 0)          # black border

    start_text = "Start"
    quit_text = "Quit to Desktop"

    while True:
        screen.blit(background, (0, 0))

        # Mouse state
        mouse_pos = pygame.mouse.get_pos()
        mouse_click = pygame.mouse.get_pressed()[0]

        # Title with border
        draw_text_with_border("2-D Platformer", FONT_LARGE, title_color, border_color,(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 3))

        # Start Option
        start_rect = draw_text_with_border(start_text, FONT_MEDIUM,hover_color if FONT_MEDIUM.render(start_text, True, option_color).get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 1.5)).collidepoint(mouse_pos) else option_color,border_color, (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 1.5))
        if start_rect.collidepoint(mouse_pos) and mouse_click:
            return

        # Quit Option
        quit_rect = draw_text_with_border(quit_text, FONT_MEDIUM, hover_color if FONT_MEDIUM.render(quit_text, True, option_color).get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 1.5 + 70)).collidepoint(mouse_pos) else option_color, border_color, (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 1.5 + 70))
        if quit_rect.collidepoint(mouse_pos) and mouse_click:
            pygame.quit()
            sys.exit()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        pygame.display.update()
        clock.tick(FPS)


if __name__ == "__main__":
    main_menu()
    Game().run()
