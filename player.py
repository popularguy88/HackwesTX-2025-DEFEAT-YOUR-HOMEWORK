import pygame
from data import *
from support import *


class Raider_Head(pygame.sprite.Sprite):
    def __init__(self, groups, position):
        super().__init__(groups)
        ### general
        self.import_assets()
        self.image = self.head_right
        self.rect = self.image.get_rect(center = position)
    

    def import_assets(self):
        self.head_right = pygame.transform.scale_by(import_image('images', 'raider_head'), 1.5)
        self.head_left = pygame.transform.flip(self.head_right, flip_x = True, flip_y = False)


    def update(self, dt):
        mouse_pos = Vector2(pygame.mouse.get_pos())

        if (mouse_pos.x < self.rect.centerx):
            self.image = self.head_left

        elif (mouse_pos.x > self.rect.centerx):
            self.image = self.head_right


class Raider_Arm(pygame.sprite.Sprite):
    def __init__(self, groups, position):
        super().__init__(groups)
        ### general
        self.import_assets()
        self.original_image = self.arm

        self.image = self.original_image
        self.rect = self.image.get_rect(center = position)

        ### data
        self.pivot = Vector2(self.rect.bottomleft)
        self.pos = position
        

    def import_assets(self):
        self.arm = pygame.transform.scale_by(import_image('images', 'raider_arm'), 1.25)
        

    def update(self, dt):

        mouse_pos = Vector2(pygame.mouse.get_pos())

        mouse_offset = mouse_pos - self.pivot
        mouse_angle = -math.degrees(math.atan2(mouse_offset.y, mouse_offset.x))

        self.image, self.rect = rotate_on_pivot(self.original_image, mouse_angle, self.pivot, self.pos)
        

class Raider_Body(pygame.sprite.Sprite):
    def __init__(self, groups, position):
        super().__init__(groups)
        ### general
        self.import_assets()
        self.image = self.body
        self.rect = self.image.get_rect(center = position)

    def import_assets(self):
        self.body = pygame.transform.scale_by(import_image('images', 'raider_body'), 1.5)

    def update(self, dt):
        pass

class Laser_Spawn(pygame.sprite.Sprite):
    def __init__(self, groups, start_pos, go_to,):
        super().__init__(groups)
        # general
        self.import_assets()
        self.image = self.laser
        self.rect = self.image.get_rect(center = start_pos)
        

        # data
        self.position_x = self.rect.centerx
        self.position_y = self.rect.centery

        start_pos_x = start_pos[0]
        start_pos_y = start_pos[1]

        self.speed_y = (go_to[1] - start_pos_y) * 2
        self.speed_x = go_to[0] - start_pos_x

        self.lifespan = 2
        self.fade_step = 255

        

    def import_assets(self):
        self.laser = import_image('images', 'laser')

    
    def update(self, dt):
        
        self.position_x += self.speed_x * dt
        self.position_y += (self.speed_y * dt)
        self.rect.centerx = round(self.position_x)
        self.rect.centery = round(self.position_y)

        new_image = self.laser
        self.fade_step -= dt * 100 ### slow down fade time?
        new_image.set_alpha(self.fade_step)
        
        self.image = new_image
        
        self.lifespan -= dt
        if (self.lifespan < 0):
            self.kill()