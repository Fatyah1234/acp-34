import pygame

pygame.init()

screen_width = 640

screen_height = 480

screen = pygame.display.set_mode((screen_width, screen_height))

pygame.display.set_caption("Add elements to my Screen")

white = (255, 255, 255)

black = (0, 0, 0)

red = (255, 0, 0)

blue = (0, 0, 255)

green = (0, 255, 0)

font_size = 36

font = pygame.font.Font(None, font_size)

text_content = "Welcome to my Game!"

text_color = black

text_surface = font.render(text_content, True, text_color)

text_rect = text_surface.get_rect(center=(screen_width // 2, 50))

rect_color = blue

rect_width = 150

rect_height = 100

rect_pos_x = (screen_width - rect_width) // 2

rect_pos_y = (screen_height - rect_height) // 2

rectangle = pygame.Rect(rect_pos_x, rect_pos_y, rect_width, rect_height)

polygon_color = green

polygon_points = [(screen_width // 2, screen_height - 100),

                  (screen_width // 2 - 50, screen_height - 20),

                  (screen_width // 2 + 50, screen_height - 20)]

running = True

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:

            running = False

    screen.fill(white)

    pygame.draw.rect(screen, rect_color, rectangle)

    pygame.draw.polygon(screen, polygon_color, polygon_points)

    screen.blit(text_surface, text_rect)

    pygame.display.flip()

pygame.quit()