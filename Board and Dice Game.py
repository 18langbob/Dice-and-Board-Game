# Imports =======================================================================================================================
import csv
import math
import sys
import time
import random
import pygame
from pygame.locals import *
# Library Initialisation ========================================================================================================
pygame.init()
framePerSec = pygame.time.Clock()

smallFont = pygame.font.Font(None, 22)
standardFont = pygame.font.Font(None, 36)
titleFont = pygame.font.Font(None, 78)


# Global Variables & Constants ==================================================================================================
FPS = 60
HEIGHT = 500
WIDTH = 900

START = pygame.event.custom_type()
gameStart = False

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Pygame Board Game")

class Dice:
    def __init__(self, x, y, width, height, text):
        self.rect = pygame.Rect(x, y, width, height)
        self.colour = (255,255,255)
        self.text = text
        self.isHovered = False

    def draw(self, screen):
        pygame.draw.rect(screen, self.colour, self.rect)
        textSurface = standardFont.render(self.text, True, (0,0,0))
        textRect = textSurface.get_rect(center=self.rect.center)
        screen.blit(textSurface, textRect)
        
    def roll(self):
        self.text = str(random.randint(1,6))
        
class Image(pygame.sprite.Sprite):
    def __init__(self, x, y, filePath):
        super().__init__()
        self.filePath = filePath
        self.pos = [x,y]
        self.surf = pygame.image.load(filePath)
        self.rect = self.surf.get_rect(center = (self.pos[0], self.pos[1]))
        
class Button:
    def __init__(self, x, y, width, height, text, colour=(0,0,255), hoverColour=(255,0,0)):
        self.rect = pygame.Rect(x, y, width, height)
        self.colour = colour
        self.hoverColour = hoverColour
        self.text = text
        self.isHovered = False

    def draw(self, screen):
        # Change colour on hover
        if self.isHovered:
            currentColour = self.hoverColour
        else:
            currentColour = self.colour

        pygame.draw.rect(screen, currentColour, self.rect)
        
        # Render text
        textSurface = standardFont.render(self.text, True, (255,255,255))
        textRect = textSurface.get_rect(center=self.rect.center)
        screen.blit(textSurface, textRect)

    def checkClick(self, event):
        # Return True if button is clicked
        if event.type == pygame.MOUSEBUTTONDOWN and self.rect.collidepoint(event.pos):
            print("working")
            return True
        return False

    def checkHover(self):
        # Check if mouse is hovering over button
        self.isHovered = self.rect.collidepoint(pygame.mouse.get_pos())

#Object Creation and Game Loop
startButton = Button(300, 200, 200, 50, "Start Game")
rollButton = Button(690,480,80,80,"Roll")
gameDice = Dice(690,50,80,80,"0")
gameBoard = Image(400,300,"Game Board.png")
while True:
    screen.fill((0,0,0))  # Clear the screen

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        

        elif startButton.checkClick(event):
            pygame.event.post(pygame.event.Event(START))
            gameStart = True
            
    if not gameStart:
        startButton.checkHover()
        startButton.draw(screen)
    else:
        rollButton.checkHover()
        rollButton.draw(screen)
        gameDice.draw(screen)
        screen.blit(gameBoard.surf,gameBoard.rect)
        if rollButton.checkClick(event):
            gameDice.roll()
            time.sleep(0.5)
    
            
    pygame.display.update()
    framePerSec.tick(20)