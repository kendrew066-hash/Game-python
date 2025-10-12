from pygame import*
LEBAR = 700
TINGGI = 500
window = display.set_mode((LEBAR, TINGGI))
display.set_caption("Nama Game Kalian")
bg = transform.scale(image.load('background.png'), (LEBAR, TINGGI))
#FPS
clock = time.Clock()
gravitasi = 0.9
FPS = 60
stop = False
mixer.init()
mixer.music.load('Bike Rides - The Green Orbs.mp3')
mixer.music.play()
jumpsound = mixer.Sound('Jump Sound Effect - Technical sp-[AudioTrimmer.com].mp3')
class GameSprite(sprite.Sprite):
  def __init__(self, img, x, y, w, h):
      super().__init__()
      self.image = transform.scale(image.load(img), (w, h))  
      self.rect = self.image.get_rect()
      self.rect.x = x
      self.rect.y = y

  def reset(self):
      window.blit(self.image, (self.rect.x, self.rect.y))
class Player(GameSprite):
    def __init__(self, img, x, y, w, h):
        super().__init__(img, x, y, w, h)
        self.vel_y = 0
        self.on_ground = False
        self.jump_power = 15 

    def update(self):
        keys = key.get_pressed()
        if keys[K_SPACE] and self.on_ground:
            self.vel_y = -self.jump_power
            jumpsound.play()
            self.on_ground = False
        self.vel_y += gravitasi
        self.rect.y += self.vel_y
        print(self.vel_y)
        if self.rect.bottom >= TINGGI - 50:
            self.rect.bottom = TINGGI - 50
            self.vel_y = 0
            self.on_ground = True
class Enemy(GameSprite):
    def __init__(self, img, x, y, w, h):
        super().__init__(img, x, y, w, h)
    def update(self):
        self.rect.x -= 6
        if self.rect.x < -50:
            self.rect.x = 800

skor = 0

font.init() 
font1 = font.SysFont('Arial', 36)
papan_skor = font1.render(f'Skor: {skor}', True, (255, 255 ,255))
pesan_mengulang = font1.render(f'Ingin mengulang? Tekan spasi!', True, (255, 255 ,255))

player = Player('player.png', 100, 200, 50, 50)
enemy1 = Enemy("enemy.png", 600, 400, 50, 50)
run = True
while run:
    clock.tick(FPS)
    for e in event.get():
       if e.type == QUIT:
           run = False
    if stop == False:
       skor += 0.1
       papan_skor = font1.render(f'Skor: {round(skor)}', True, (255, 255 ,255))
       if sprite.collide_rect(player, enemy1):
           stop = True
       window.blit(bg, (0,0))
       player.reset()
       player.update()
       enemy1.reset()
       enemy1.update()
       window.blit(papan_skor, (10,10))
    if stop == True:
        keys = key.get_pressed()
        window.blit(pesan_mengulang, (105, 250))
        if keys[K_SPACE]:
            stop = False
            Enemy.rect.x = 800
    display.update()
# 