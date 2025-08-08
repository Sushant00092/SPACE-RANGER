# laser
import pygame

class Laser(pygame.sprite.Sprite):
    def __init__(self,sr):
        super().__init__()
        self.screen = sr.screen
        # for laser color
        self.laser_color = (255,0,0)
        # for laser dimension 
        self.laser_height = 25
        self.laser_width = 3

        self.rect = pygame.Rect(0 , 0 , self.laser_width, self.laser_height)
        # so that the laser comes out from the rockets top
        self.rect.midtop = sr.rocket.rocket_rect.midtop
        # for laser speed
        self.laser_speed = 2

    def update(self):
        self.rect.y -= self.laser_speed 
    
    def laser_draw(self):
        pygame.draw.rect(self.screen , self.laser_color , self.rect)