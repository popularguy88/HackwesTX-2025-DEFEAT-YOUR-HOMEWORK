import pygame
from data import *
from support import *

class Red_Enemy(pygame.sprite.Sprite):
    def __init__(self, groups, position, course):
        super().__init__(groups)
        # general
        self.import_assets()

        self.image = self.original_image
        self.rect = self.image.get_rect(center = position)

        self.mask = pygame.mask.from_surface(self.image)
        self.image_damage = self.mask.to_surface()
        self.image_damage.set_colorkey((0, 0, 0))

        # data
        self.position_x = self.rect.centerx
        self.position_y = self.rect.centery
        self.course = course

        self.speed_x = random.randrange(-40, -30)
        self.speed_y = 0
        self.health = 2
        self.damage_image_timer = -1
    

    def import_assets(self):
        self.original_image = import_image('images', 'red_enemy')
    

    def take_damage(self):
        self.health -= 1
        self.image = self.image_damage
        self.damage_image_timer = 0.1

        if (self.health < 1):
            self.kill()
            return 1
        
        return 0


    def update(self, dt):
        self.position_x += self.speed_x * dt
        self.position_y += 0

        self.rect.centerx = round(self.position_x)
        self.rect.centery = round(self.position_y)

        if not self.damage_image_timer < 0.0:
            self.damage_image_timer -= dt
            if (self.damage_image_timer < 0.0):
                self.damage_image_timer = -1
                self.image = self.original_image

class Blue_Enemy(pygame.sprite.Sprite):
    def __init__(self, groups, position, course):
        super().__init__(groups)
        # general
        self.import_assets()

        self.image = self.original_image
        self.rect = self.image.get_rect(center = position)

        self.mask = pygame.mask.from_surface(self.image)
        self.image_damage = self.mask.to_surface()
        self.image_damage.set_colorkey((0, 0, 0))

        # data
        self.position_x = self.rect.centerx
        self.position_y = self.rect.centery
        self.course = course

        self.speed_x = random.randrange(-45, -35)
        self.speed_y = 0
        self.health = 4
        self.damage_image_timer = -1
    

    def import_assets(self):
        self.original_image = import_image('images', 'blue_enemy')
    

    def take_damage(self):
        self.health -= 1
        self.image = self.image_damage
        self.damage_image_timer = 0.1

        if (self.health < 1):
            self.kill()
            return 1
        
        return 0


    def update(self, dt):
        self.position_x += self.speed_x * dt
        self.position_y += 0

        self.rect.centerx = round(self.position_x)
        self.rect.centery = round(self.position_y)

        if not self.damage_image_timer < 0.0:
            self.damage_image_timer -= dt
            if (self.damage_image_timer < 0.0):
                self.damage_image_timer = -1
                self.image = self.original_image

class Green_Enemy(pygame.sprite.Sprite):
    def __init__(self, groups, position, course):
        super().__init__(groups)
        # general
        self.import_assets()

        self.image = self.original_image
        self.rect = self.image.get_rect(center = position)

        self.mask = pygame.mask.from_surface(self.image)
        self.image_damage = self.mask.to_surface()
        self.image_damage.set_colorkey((0, 0, 0))

        # data
        self.position_x = self.rect.centerx
        self.position_y = self.rect.centery
        self.course = course

        self.speed_x = random.randrange(-50, -40)
        self.speed_y = 0
        self.health = 6
        self.damage_image_timer = -1
    

    def import_assets(self):
        self.original_image = import_image('images', 'green_enemy')
    

    def take_damage(self):
        self.health -= 1
        self.image = self.image_damage
        self.damage_image_timer = 0.1

        if (self.health < 1):
            self.kill()
            return 1
        
        return 0


    def update(self, dt):
        self.position_x += self.speed_x * dt
        self.position_y += 0

        self.rect.centerx = round(self.position_x)
        self.rect.centery = round(self.position_y)

        if not self.damage_image_timer < 0.0:
            self.damage_image_timer -= dt
            if (self.damage_image_timer < 0.0):
                self.damage_image_timer = -1
                self.image = self.original_image
    
class Yellow_Enemy(pygame.sprite.Sprite):
    def __init__(self, groups, position, course):
        super().__init__(groups)
        # general
        self.import_assets()

        self.image = self.original_image
        self.rect = self.image.get_rect(center = position)

        self.mask = pygame.mask.from_surface(self.image)
        self.image_damage = self.mask.to_surface()
        self.image_damage.set_colorkey((0, 0, 0))

        # data
        self.position_x = self.rect.centerx
        self.position_y = self.rect.centery
        self.course = course

        self.speed_x = random.randrange(-55, -45)
        self.speed_y = 0
        self.health = 8
        self.damage_image_timer = -1
    

    def import_assets(self):
        self.original_image = import_image('images', 'yellow_enemy')
    

    def take_damage(self):
        self.health -= 1
        self.image = self.image_damage
        self.damage_image_timer = 0.1

        if (self.health < 1):
            self.kill()
            return 1
        
        return 0


    def update(self, dt):
        self.position_x += self.speed_x * dt
        self.position_y += 0

        self.rect.centerx = round(self.position_x)
        self.rect.centery = round(self.position_y)

        if not self.damage_image_timer < 0.0:
            self.damage_image_timer -= dt
            if (self.damage_image_timer < 0.0):
                self.damage_image_timer = -1
                self.image = self.original_image