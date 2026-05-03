from pygame import *
from random import randint

import math



class GameSprite(sprite.Sprite):
    def __init__(self, image_file, x, y, speed, size_x, size_y):
        super().__init__()
        self.image = transform.scale(image.load(image_file), (size_x, size_y))
        self.speed = speed
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))


class Player(GameSprite):
    def update(self):
        keys = key.get_pressed()
        if keys[K_LEFT] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys[K_RIGHT] and self.rect.x < width - 70:
            self.rect.x += self.speed

    def fire(self):
        # Пуля летит прямо вверх (90°)
        bullet = Bullet("bullet.png", self.rect.centerx, self.rect.top, 15, 20, 15, 90)
        # Пуля летит вправо вверх 
        bullet1 = Bullet("bullet.png", self.rect.centerx, self.rect.top, 15, 20, 15, 80)
        # Пуля летит влево вверх 
        bullet2 = Bullet("bullet.png", self.rect.centerx, self.rect.top, 15, 20, 15, 100)

        bullets.add(bullet)
        bullets.add(bullet1)
        bullets.add(bullet2)

class Asteroid(GameSprite):
    def update(self):
        global lost
        self.rect.y += self.speed
        if self.rect.y > height:
            self.rect.x = randint(80, width - 80)
            self.rect.y = -50

class Enemy(GameSprite):
    def update(self):
        global lost
        self.rect.y += self.speed
        if self.rect.y > height:
            self.rect.x = randint(80, width - 80)
            self.rect.y = -50
            lost += 1


class Bullet(GameSprite):
    def __init__(self, image_file, x, y, speed, size_x, size_y, angle=90):
        super().__init__(image_file, x, y, speed, size_x, size_y)
        self.angle = angle

        # Переводим угол в радианы и вычисляем компоненты скорости
        angle_radians = math.radians(self.angle)
        self.dx = self.speed * math.cos(angle_radians)
        self.dy = -self.speed * math.sin(angle_radians)  # Минус — ось Y в Pygame направлена вниз

        # Поворачиваем изображение пули в направлении полёта
        self.image = transform.rotate(self.image, -self.angle)

    def update(self):
        # Обновляем позицию на основе компонентов скорости
        self.rect.x += self.dx
        self.rect.y += self.dy

        # Удаляем пулю, если она вышла за границы экрана
        if (self.rect.right < 0 or self.rect.left > width or
            self.rect.bottom < 0 or self.rect.top > height):
            self.kill()





width = 700
height = 500
window = display.set_mode((width, height))
display.set_caption("шутер228")
background = transform.scale(image.load("galaxy.jpg"), (width, height))
mixer.init()
mixer.music.load("space.ogg")
mixer.music.play()
fire_sound = mixer.Sound("fire.ogg")

score = 0
lost = 0
max_lost = 3
max_score = 100  
life = 3

font.init()
font1 = font.SysFont("Arial", 36)
font2 = font.SysFont("Arial", 80)
win = font2.render("YOU WIN!", True, (0, 180, 0))
lose = font2.render("YOU LOSE!", True, (180, 0, 0))
clock = time.Clock()
FPS = 60
finish = False
game = True
player = Player("rocket.png", 5, height - 100, 10, 80, 100)
monsters = sprite.Group()
asters = sprite.Group()
for i in range(5):
    monster = Enemy("ufo.png", randint(0, width - 80), -40, randint(1, 4), 80, 50)
    monsters.add(monster)
for i in range(3):
    aster = Asteroid("asteroid.png", randint(0, width - 80), -40, randint(1, 4), 80, 50)
    asters.add(aster)
bullets = sprite.Group()
while game:
    for e in event.get():
        if e.type == QUIT:
            game = False
        elif e.type == KEYDOWN:
            if e.key == K_SPACE:
                fire_sound.play()
                player.fire()


    if finish != True:
        window.blit(background, (0, 0))
        text = font1.render("Счет: " + str(score), True, (255, 255, 255))
        window.blit(text, (10, 20))
        text_lose = font1.render("Пропущено: " + str(lost), True, (255, 255, 255))
        window.blit(text_lose, (10, 50))
        player.update()
        monsters.update()
        asters.update()
        bullets.update()
        player.reset()
        asters.draw(window)
        monsters.draw(window)
        bullets.draw(window)
        if sprite.spritecollide(player, monsters, False) or sprite.spritecollide(player, asters, False):
            sprite.spritecollide(player, monsters, True)
            sprite.spritecollide(player, asters, True)
            life -= 1
        collides = sprite.groupcollide(monsters, bullets, True, True)
        for c in collides:
            score += 1
            monster = Enemy("ufo.png", randint(0, width - 80), -40, randint(1, 4), 80, 50)
            monsters.add(monster)
        if life == 0 or lost >= max_lost:
            finish = True
            window.blit(lose, (175, 200))
        if score >= max_score:
            finish = True
            window.blit(win, (200, 200))
        life_text = font2.render(str(life), True, (255, 255, 255))
        window.blit(life_text, (325, 50))
    else:
        finish = False
        bull = 8
        score = 0
        lost = 0
        num_bullet = 0
        life = 3
        for b in bullets:
            b.kill()
        for m in monsters:
            m.kill()
        time.delay(3000)
        for i in range(5):
            monster = Enemy("ufo.png", randint(0, width - 80), -40, randint(1, 4), 80, 50)
            monsters.add(monster)
        for i in range(5):
            aster = Asteroid("asteroid.png", randint(0, width - 80), -40, randint(1, 4), 80, 50)
            asters.add(aster)
    display.update()
    clock.tick(FPS)