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
standardFont = pygame.font.Font(None, 36)
# Global Variables & Constants ==================================================================================================

HEIGHT = 500
WIDTH = 900

START = pygame.event.custom_type()
gameStart = False
hasMovedUpThisTurn = False
direction = 1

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
        if event.type == pygame.MOUSEBUTTONDOWN and self.rect.collidepoint(event.pos):
            return True
        return False

    def checkHover(self):
        self.isHovered = self.rect.collidepoint(pygame.mouse.get_pos())

class Player:
    def __init__(self,x,y):
        self.pos = [x,y]
        self.surf = pygame.Surface((20,20))
        self.surf.fill((255,0,0))
        self.rect = self.surf.get_rect(center = (self.pos[0], self.pos[1]))
        
    
#Object Creation and Game Loop
startButton = Button(300, 200, 200, 50, "Start Game")
rollButton = Button(690,480,80,80,"Roll")
gameDice = Dice(690,50,80,80,"0")
gameBoard = Image(400,300,"Game Board.png")
player1 = Player(125,425)
while True:
    screen.fill((0,0,0))
    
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
        screen.blit(player1.surf,player1.rect)
        if rollButton.checkClick(event):
            gameDice.roll()
            time.sleep(0.3)
            for i in range(0, int(gameDice.text)): #125 and 675 are the co-ords of the centres of the edge spaces of the board
                if (player1.pos[0] == 125 or player1.pos[0] == 675) and (not hasMovedUpThisTurn) and not ((player1.pos[0] == 125) and (player1.pos[1] == 425)) and not ((player1.pos[0] == 125) and (player1.pos[1] == 175)):
                    hasMovedUpThisTurn = True
                    direction *= -1
                    player1.pos[1] -= 50
                else:
                    if (player1.pos[0] == 125) and (player1.pos[1] == 175):
                        direction *= -1 #To rebound the player so extra dice rolls send them backwards
                    player1.pos[0] += 50 * direction
                    hasMovedUpThisTurn = False
                screen.fill((0,0,0))
                rollButton.draw(screen)
                gameDice.draw(screen)
                screen.blit(gameBoard.surf,gameBoard.rect)
                
                player1.rect = player1.surf.get_rect(center = (player1.pos[0], player1.pos[1]))
                screen.blit(player1.surf,player1.rect)
                pygame.display.update()
                time.sleep(0.3)
            if player1.pos[1] == 175 : #To make sure they keep going the right way
                direction = -1
            
    
    pygame.display.update()
    framePerSec.tick(20)