import pygame
from data import *
from support import *
from player import *
from canvas import *
from enemy import *


class Game:     
    def __init__(self):
        # general
        pygame.init()
        self.display_surface = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption('DEFEAT YOUR ASSIGNMENTS!')
        self.is_running = True
        self.is_alive = True
        self.clock = pygame.time.Clock()
        self.font_big = pygame.font.Font(None, 50)
        self.font_mid = pygame.font.Font(None, 30)
        self.font_small = pygame.font.Font(None, 25)
        self.font_smallex = pygame.font.Font(None, 20)
        


        # imports
        self.import_assets()
        
        # groups
        self.all_sprites = pygame.sprite.Group() # used to update everything
        self.player_group = pygame.sprite.LayeredUpdates()
        self.laser_group = pygame.sprite.Group()
        self.enemy_group = pygame.sprite.Group()

        # data

        self.raider_body = Raider_Body((self.all_sprites, self.player_group), (WINDOW_WIDTH / 2, WINDOW_HEIGHT - 35))
        self.raider_head = Raider_Head((self.all_sprites, self.player_group), (WINDOW_WIDTH / 2, WINDOW_HEIGHT - 120))
        self.raider_arm = Raider_Arm((self.all_sprites, self.player_group), (WINDOW_WIDTH / 2 + 110, WINDOW_HEIGHT - 85))
        
        self.player_group.add(self.raider_body)
        self.player_group.add(self.raider_head)
        self.player_group.add(self.raider_arm)

        self.tutorial_cooldown = 7
        self.attack_cooldown = 1
        self.points = 0
        self.health = 3

        # canvas data
        ### print(f"DEBUG: Processing item: '{assignment.get('name')}' (ID: {assignment.get('id')})")
        self.upcoming_assignments = get_all_upcoming_assignments()
        self.enemy_cooldown = 4


        
        
    
    def import_assets(self):
        self.background = import_image('images', 'background', format = 'jpg')
        self.audio = audio_importer('sounds')
        self.audio['background'].set_volume(0.05)
        self.audio['background'].play(loops = -1)


    def move_player(self):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
            for item in self.player_group:
                
                if hasattr(item, 'pivot'):
                    
                    pivotx, pivoty = item.pivot[0], item.pivot[1]
                    pivotx -= 3
                    item.pivot.update(pivotx, pivoty)

                    new_pos_x = item.pos[0] - 3

                    item.rect.centerx -= 3
                    item.pos = (new_pos_x, item.pos[1])

                else:
                    item.rect.centerx -= 3
        if keys[pygame.K_d]:
            for item in self.player_group:
                
                if hasattr(item, 'pivot'):
                    pivotx, pivoty = item.pivot[0], item.pivot[1]
                    pivotx += 3
                    item.pivot.update(pivotx, pivoty)

                    new_pos_x = item.pos[0] + 3

                    item.rect.centerx += 3
                    item.pos = (new_pos_x, item.pos[1])

                else:
                    item.rect.centerx += 3

    def player_shoot(self):
        
        if self.attack_cooldown < 0:
            self.attack_cooldown = 0.25 

            laser = Laser_Spawn((self.all_sprites, self.laser_group), (self.raider_arm.rect.center), (pygame.mouse.get_pos()))
            self.laser_group.add(laser)
            self.audio['shoot'].set_volume(0.05)
            self.audio['shoot'].play()


    def spawn_enemy(self):

        if self.enemy_cooldown < 0:
            self.enemy_cooldown = 3
            random_class = random.choice(self.upcoming_assignments)

            ### spawn enemy
            if self.points < 5:
                enemy = Red_Enemy((self.all_sprites, self.enemy_group),
                                   (WINDOW_WIDTH + 40, random.randrange(0, 450)), random_class.get('name'))
                self.enemy_group.add(enemy)
            
            if self.points < 10 and self.points >= 5:
                enemy = Red_Enemy((self.all_sprites, self.enemy_group),
                                   (WINDOW_WIDTH + 40, random.randrange(0, 450)), random_class.get('name'))
                self.enemy_group.add(enemy)
                enemy = Red_Enemy((self.all_sprites, self.enemy_group),
                                   (WINDOW_WIDTH + 40, random.randrange(0, 450)), random_class.get('name'))
                self.enemy_group.add(enemy)
            
            if self.points < 15 and self.points >= 10:
                enemy = Blue_Enemy((self.all_sprites, self.enemy_group),
                                   (WINDOW_WIDTH + 40, random.randrange(0, 450)), random_class.get('name'))
                self.enemy_group.add(enemy)

            if self.points < 20 and self.points >= 15:
                enemy = Red_Enemy((self.all_sprites, self.enemy_group),
                                   (WINDOW_WIDTH + 40, random.randrange(0, 450)), random_class.get('name'))
                self.enemy_group.add(enemy)
                enemy = Blue_Enemy((self.all_sprites, self.enemy_group),
                                   (WINDOW_WIDTH + 40, random.randrange(0, 450)), random_class.get('name'))
                self.enemy_group.add(enemy)
            
            if self.points < 25 and self.points >= 20:
                enemy = Green_Enemy((self.all_sprites, self.enemy_group),
                                   (WINDOW_WIDTH + 40, random.randrange(0, 450)), random_class.get('name'))
                self.enemy_group.add(enemy)
            
            if self.points < 30 and self.points >= 25:
                enemy = Red_Enemy((self.all_sprites, self.enemy_group),
                                   (WINDOW_WIDTH + 40, random.randrange(0, 450)), random_class.get('name'))
                self.enemy_group.add(enemy)
                enemy = Green_Enemy((self.all_sprites, self.enemy_group),
                                   (WINDOW_WIDTH + 40, random.randrange(0, 450)), random_class.get('name'))
                self.enemy_group.add(enemy)
            
            if self.points < 35 and self.points >= 30:
                enemy = Yellow_Enemy((self.all_sprites, self.enemy_group),
                                   (WINDOW_WIDTH + 40, random.randrange(0, 450)), random_class.get('name'))
                self.enemy_group.add(enemy)

            if self.points < 40 and self.points >= 35:
                enemy = Green_Enemy((self.all_sprites, self.enemy_group),
                                   (WINDOW_WIDTH + 40, random.randrange(0, 450)), random_class.get('name'))
                self.enemy_group.add(enemy)
                enemy = Blue_Enemy((self.all_sprites, self.enemy_group),
                                   (WINDOW_WIDTH + 40, random.randrange(0, 450)), random_class.get('name'))
                self.enemy_group.add(enemy)
            
            if self.points >= 40:
                enemy = Yellow_Enemy((self.all_sprites, self.enemy_group),
                                   (WINDOW_WIDTH + 40, random.randrange(0, 450)), random_class.get('name'))
                self.enemy_group.add(enemy)
                enemy = Green_Enemy((self.all_sprites, self.enemy_group),
                                   (WINDOW_WIDTH + 40, random.randrange(0, 450)), random_class.get('name'))
                self.enemy_group.add(enemy)
            
            if self.points >= 60:
                enemy = Yellow_Enemy((self.all_sprites, self.enemy_group),
                                   (WINDOW_WIDTH + 40, random.randrange(0, 450)), random_class.get('name'))
                self.enemy_group.add(enemy)
                enemy = Green_Enemy((self.all_sprites, self.enemy_group),
                                   (WINDOW_WIDTH + 40, random.randrange(0, 450)), random_class.get('name'))
                self.enemy_group.add(enemy)
                enemy = Yellow_Enemy((self.all_sprites, self.enemy_group),
                                   (WINDOW_WIDTH + 40, random.randrange(0, 450)), random_class.get('name'))
                self.enemy_group.add(enemy)
                enemy = Green_Enemy((self.all_sprites, self.enemy_group),
                                   (WINDOW_WIDTH + 40, random.randrange(0, 450)), random_class.get('name'))
                self.enemy_group.add(enemy)



    def check_collisions(self):
        for laser in self.laser_group:
            collisions = pygame.sprite.spritecollide(laser, self.enemy_group, False)
            for enemy in collisions:
                oldpoints = self.points
                self.points += enemy.take_damage()
                self.audio['damage'].set_volume(0.05)
                self.audio['damage'].play()
                if oldpoints < self.points:
                    self.audio['enemydie'].set_volume(0.05)
                    self.audio['enemydie'].play()
                laser.kill()
        
        for enemy in self.enemy_group:
            if enemy.rect.centerx < 0:
                self.health -= 1
                self.audio['hurt'].set_volume(0.05)
                self.audio['hurt'].play()
                if self.health < 1:
                    self.is_alive = False
                    self.audio['lose'].set_volume(0.05)
                    self.audio['lose'].play()
                enemy.kill()




    def draw_and_update(self, dt):
        
        self.all_sprites.update(dt)
        self.display_surface.blit(self.background, (0, 0))

        if self.tutorial_cooldown > 0:
            text = self.font_big.render('YOUR ASSIGNMENTS ARE COMING', True, 'red')
            self.display_surface.blit(text, (100, 100))
            text = self.font_mid.render('USE \'A\' AND \'D\' TO MOVE', True, 'red')
            self.display_surface.blit(text, (260, 175))
            text = self.font_mid.render('CLICK TO SHOOT', True, 'red')
            self.display_surface.blit(text, (300, 225))
            text = self.font_big.render('SURVIVE', True, 'red')
            self.display_surface.blit(text, (300, 300))

       
        self.laser_group.draw(self.display_surface)
        self.enemy_group.draw(self.display_surface)
        self.player_group.draw(self.display_surface)

        text = self.font_mid.render('Health: ' + str(self.health), True, 'pink')
        self.display_surface.blit(text, (25, WINDOW_HEIGHT - 100))
        text = self.font_mid.render('Points: ' + str(self.points), True, 'pink')
        self.display_surface.blit(text, (685, WINDOW_HEIGHT - 100))

        for enemy in self.enemy_group:
            text = self.font_small.render(enemy.course, True, 'black')
            self.display_surface.blit(text, (enemy.rect.centerx - 50, enemy.rect.centery))
        
        if not self.is_alive:
            text = self.font_big.render('YOU FAILED YOUR ASSIGNMENTS!!', True, 'red')
            self.display_surface.blit(text, (100, 100))

        pygame.display.update()



    def run(self):
        while self.is_running:
            dt = self.clock.tick(60) / 1000
            self.attack_cooldown -= dt
            self.enemy_cooldown -= dt
            self.tutorial_cooldown -= dt

            events = pygame.event.get()
            for event in events:
                if event.type == pygame.QUIT:
                    self.is_running = False
                if event.type == pygame.MOUSEBUTTONDOWN:
                    self.player_shoot()
            
            self.move_player()

            self.spawn_enemy()

            self.check_collisions()

            self.draw_and_update(dt)

            






game = Game()
game.run()
