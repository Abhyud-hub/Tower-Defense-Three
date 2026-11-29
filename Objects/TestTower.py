import pygame
import time
import math
from Tower import Tower
from Weapon import Weapon
from utiles import pixel_collision
class TestTower(Tower):
    
    def __init__(self, x, y, health, image, level, enemies):
        super.__init__(health, image, level, x, y)
        self.weapon = Weapon(x, y, 5, 1)
        self.total_weapons = []
        self.enemies = enemies

    def attack(self):
        for enemy in self.enemies:
            if self.circle_collision(enemy):
                self.turn_to(enemy)
                self.weapon.angle = self.angle
                self.weapon.move_straight()



    





