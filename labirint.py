from pygame import*
from random import*
#from time import*

display.set_caption("Maze")
bg = (128, 117, 184) 
win_width = 900
win_height = 600
window = display.set_mode((win_width, win_height)) #ukuran buat game (wide, length)
#clock = time.Clock()

mixer.init()
mixer.music.load('Bgm.mp3')
mixer.music.play()

peluru_sfx = mixer.Sound("Gunshot.mp3")

class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, sizex, sizey):
        sprite.Sprite.__init__(self)
        self.image = transform.scale(image.load(player_image), (sizex,sizey))
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y

    def reset(self):
        window.blit(self.image,(self.rect.x, self.rect.y))

class Player(GameSprite):
    penanda = "kiri"
    bullet_speed = 0
    def __init__(self, player_image, player_x, player_y, sizex, sizey, speed_x, speed_y):
        GameSprite.__init__(self, player_image, player_x, player_y, sizex, sizey)
        self.images = self.image
        self.x_speed = speed_x
        self.y_speed = speed_y
    def update(self):
        if self.x_speed < 0:
            self.image = transform.flip(self.images, True, False)
            self.penanda = "kiri"
        elif self.x_speed > 0:
            self.penanda = "kanan"
            self.image = self.images

        # horizontal movement first
        if player.rect.x <= win_width-80 and player.x_speed > 0 or player.rect.x >= 0 and player.x_speed < 0:
            self.rect.x += self.x_speed
        # if we go behind the wall, we'll stand right up to it
            platforms_touched = sprite.spritecollide(self, walls, False)
            if self.x_speed > 0: # we're going to the right, the character's right edge appears right up to the left edge of the wall
                for p in platforms_touched:
                    self.rect.right = min(self.rect.right, p.rect.left) # if several walls were touched at once, then the right edge is the minimum possible
            elif self.x_speed < 0: #kearah kiri
                for p in platforms_touched:
                    self.rect.left = max(self.rect.left, p.rect.right)
        if player.rect.y <= win_height-80 and player.y_speed > 0 or player.rect.y >= 0 and player.y_speed < 0:
            self.rect.y += self.y_speed

            platforms_touched = sprite.spritecollide(self, walls, False)
            if self.y_speed > 0:
                for p in platforms_touched:
                    self.y_speed = 0
                    if p.rect.top < self.rect.bottom:
                        self.rect.bottom = p.rect.top
            elif self.y_speed < 0:
                for p in platforms_touched:
                    self.y_speed = 0
                    self.rect.top = max(self.rect.top, p.rect.bottom)
                    

    def Fire(self):
        if self.penanda == "kiri":
            self.bullet_speed = -10
        else:
            self.bullet_speed = 10
        bullet = Bullet('bullet.png', self.rect.right, self.rect.centery, 15, 20, self.bullet_speed, self.penanda)
        bullets.add(bullet)

class Enemy(GameSprite):
    penanda = "kiri"
    penanda2 = "atas"
    def __init__(self, enemy_image, enemy_x, enemy_y, sizex, sizey, speed_x):
        GameSprite.__init__(self, enemy_image, enemy_x, enemy_y, sizex, sizey)
        self.images = self.image
        self.x_speed = speed_x
    def update(self):
        if self.penanda == "kiri":
            self.image = transform.flip(self.images, True, False)
        elif self.penanda == "kanan":
            self.image = self.images
        #movement    
        if self.rect.x <=  420:
            self.penanda = "kanan"    
        if self.rect.x >= win_width - 85:
            self.penanda = "kiri"
        if self.penanda == "kiri":
            self.rect.x -= self.x_speed
        else:
            self.rect.x += self.x_speed

    def update2(self):
        if self.rect.y <=  0:
            self.penanda2 = "bawah"    
        if self.rect.y >= win_height - 85:
            self.penanda2 = "atas"
        if self.penanda2 == "atas":
            self.rect.y -= self.x_speed
        else:
            self.rect.y += self.x_speed

class Bullet(GameSprite):
    def __init__(self, enemy_image, enemy_x, enemy_y, sizex, sizey, speed_x, penanda):
        GameSprite.__init__(self, enemy_image, enemy_x, enemy_y, sizex, sizey)
        self.images = self.image
        self.x_speed = speed_x
        self.penanda = penanda
        if self.penanda == "kiri":
            self.image = transform.flip(self.images, True, False)
        elif self.penanda == "kanan":
            self.image = self.images 
   
    def update(self): 
        
        self.rect.x += self.x_speed
        if self.rect.x > win_width+10 or self.rect.x<0:
            self.kill()

wall1 = GameSprite('platform_v.png',win_width/2 - win_width/3,win_width/2,300,50)
wall2 = GameSprite('platform_h.png',370,100,50,400)
walls = sprite.Group(wall1, wall2)
player = Player('blughost.png', 5, win_height-80, 80, 80, 0, 0)
monster1 = Enemy('evilghost.png', win_width - 80, 150, 80, 80, 5)
monster2 = Enemy('evilghost.png', 100, 0, 80, 80, 5)
finish = GameSprite("pac-1.png", win_width-85,win_height-100,80,80)
bullets = sprite.Group()
monsters = sprite.Group()
monsters.add(monster1, monster2)

Run = True
Game_over = False
while Game_over != True:
    time.delay(50)

    for e in event.get():
        if e.type == QUIT:
            Game_over = True
        elif e.type == KEYDOWN:
            if e.key == K_a:
                player.x_speed = -5
            elif e.key == K_d:
                player.x_speed = 5
            elif e.key == K_w:
                player.y_speed = -5
            elif e.key == K_s:
                player.y_speed = 5
            elif e.key == K_SPACE:
                player.Fire()
                peluru_sfx.play()

        elif e.type == KEYUP:
            if e.key == K_a:
                player.x_speed = 0
            elif e.key == K_d:
                player.x_speed = 0
            elif e.key == K_w:
                player.y_speed = 0
            elif e.key == K_s:
                player.y_speed = 0
        
    if Run:
        window.fill(bg)

        walls.draw(window)
        monsters.draw(window)
        monster1.update()
        monster2.update2()
        player.reset()
        player.update()
        bullets.draw(window)
        bullets.update()
        finish.reset()

        sprite.groupcollide(monsters, bullets, True, True) #Delete the collision
        sprite.groupcollide(walls, bullets, False, True)
        if sprite.collide_rect(player, finish):
            Run = False
            img = image.load("wowie.png")
            window.fill((255,255,255))
            window.blit(transform.scale(img, (win_width, win_height)), (0, 0))

        if sprite.spritecollide(player, monsters, False):
            Run = False
            img = image.load("Gaem overh.jpg")
            window.fill((255,255,255))
            window.blit(transform.scale(img, (win_width, win_height)), (0, 0))

    display.update()