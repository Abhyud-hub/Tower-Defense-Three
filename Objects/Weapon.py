import pygame
import time
import math
from utiles import blit_rotate_center

class Weapon:
    def __init__(self, x, y, vel, img):
        self.x = x
        self.y = y
        self.vel = vel
        self.img = img
        self.angle = 0

    def draw(self, win):
        blit_rotate_center(win, self.img, (self.x, self.y), self.angle)

    def move_straight(self):
        
            radians = math.radians(self.angle)
            vertical = math.cos(radians) * self.vel
            horizontal = math.sin(radians) * self.vel
            self.weapon_x -= horizontal
            self.weapon_y -= vertical
