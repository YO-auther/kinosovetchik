import pygame
pygame.init()

red = (255, 0, 0)
green = (0, 255, 0)
blue = (0, 0, 255)
black = (0, 0, 0)
white = (255, 255, 255)

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Lol Game")

pygame.fill(black)
circle = pygame.draw.circle (red)
player = pygame.draw.circle (screen, blue, (100, 100), 5)


pygame.display.flip()