import math
import pygame
import sys
import random
import os

from scripts.utils import load_image, load_images, Animation
from scripts.entities import Player, Enemy
from scripts.tilemap import Tilemap
from scripts.clouds import Clouds
from scripts.particle import Particle
from scripts.spark import Spark


# DECLARATION OF GLOBAL VARIABLES

SCREEN_WIDTH = 640
SCREEN_HEIGHT = 480
FPS = 60


# CLASSES
class Game:
    def __init__(self, level=0):

        pygame.init()

        pygame.display.set_caption('Ninja Fury')
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        self.display = pygame.Surface((320, 240), pygame.SRCALPHA)
        self.display_2 = pygame.Surface((320, 240))

        self.game_won = False

        self.level_times = []  # list of seconds per level
        self.current_level_start_time = pygame.time.get_ticks()

        self.total_kills = 0
        self.total_respawns = 0
        self.final_level_reached = 0

        self.clock = pygame.time.Clock()
        self.level_timer = 0

        self.score = 0
        self.level_count = 1

        self.font = pygame.font.SysFont('Broken Console Bold.tff', 24)
        self.font_H = pygame.font.SysFont('PixelPuff.tff', 30)
        self.start_time = pygame.time.get_ticks()

        self.movement = [False, False]

        self.assets = {
            'decor' : load_images('tiles/decor'),
            'grass': load_images('tiles/grass'),
            'large_decor': load_images('tiles/large_decor'),
            'stone': load_images('tiles/stone'),
            'player' : load_image('entities/player.png'),
            'background': load_image('background.png'),
            'clouds': load_images('clouds'),
            'enemy/idle' : Animation(load_images('entities/enemy/idle'), img_dur=6),
            'enemy/run': Animation(load_images('entities/enemy/run'), img_dur=4),
            'player/idle' : Animation(load_images('entities/player/idle'), img_dur=6),
            'player/run': Animation(load_images('entities/player/run'), img_dur=4),
            'player/jump': Animation(load_images('entities/player/jump')),
            'player/slide': Animation(load_images('entities/player/slide')),
            'player/wall_slide': Animation(load_images('entities/player/wall_slide')),
            'particle/leaf' : Animation(load_images('particles/leaf'), img_dur=20, loop=False),
            'particle/particle': Animation(load_images('particles/particle'), img_dur=6, loop=False),
            'gun' : load_image('gun.png'),
            'projectile' : load_image('projectile.png'),
        }

        self.sfx = {
            'jump' : pygame.mixer.Sound('data/sfx/jump.wav'),
            'dash': pygame.mixer.Sound('data/sfx/dash.wav'),
            'hit': pygame.mixer.Sound('data/sfx/hit.wav'),
            'shoot': pygame.mixer.Sound('data/sfx/shoot.wav'),
            'ambience': pygame.mixer.Sound('data/sfx/ambience.wav'),
        }

        self.sfx['ambience'].set_volume(0.2)
        self.sfx['shoot'].set_volume(0.4)
        self.sfx['hit'].set_volume(0.8)
        self.sfx['dash'].set_volume(0.3)
        self.sfx['jump'].set_volume(0.7)

        self.clouds = Clouds(self.assets['clouds'], count=16)

        self.player = Player(self,  (50, 50), (8, 15))

        self.tilemap = Tilemap(self, tile_size=16)

        self.level = level
        self.load_level(self.level)

        self.screenshake = 0

    def load_level(self, map_id):
        #data/maps/' + str(map_id) + '
        self.tilemap.load('data/maps/' + str(map_id) + '.json')

        self.leaf_spawners = []
        for tree in self.tilemap.extract([('large_decor', 2)], keep=True):
            self.leaf_spawners.append(pygame.Rect(4 + tree['pos'][0], 4 + tree['pos'][1], 23, 13))

        self.enemies = []
        for spawner in self.tilemap.extract([('spawners', 0), ('spawners', 1)]):
            if spawner['variant'] == 0:
                self.player.pos = spawner['pos']
                self.player.air_time = 0
            else:
                self.enemies.append(Enemy(self, spawner['pos'], (8, 15)))

        self.projectiles = []
        self.particles = []
        self.sparks = []

        self.scroll = [0, 0]
        self.dead = 0

        self.transition = -30

        self.level_timer = 0

    def run(self):
        pygame.mixer.music.load('data/music.wav')
        pygame.mixer.music.set_volume(0.5)
        pygame.mixer.music.play(-1)

        self.sfx['ambience'].play(-1)

        while True:
            # Fills the frame again per frame with BG color
            self.display.fill((0, 0, 0, 0))
            if self.game_won:
                self.screen.fill((0, 0, 0))  # Clear screen
                win_text = self.font.render("YOU WIN!", True, (255, 255, 255))
                sub_text = self.font.render("Press ESC to quit", True, (200, 200, 200))
                self.screen.blit(win_text, ((SCREEN_WIDTH - win_text.get_width()) // 2, SCREEN_HEIGHT // 2 - 20))
                self.screen.blit(sub_text, ((SCREEN_WIDTH - sub_text.get_width()) // 2, SCREEN_HEIGHT // 2 + 10))
                pygame.display.update()

                # Wait for ESC or quit
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        pygame.quit()
                        sys.exit()
                    if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                        pygame.quit()
                        sys.exit()
                self.clock.tick(FPS)
                continue  # Skip the rest of the loop

            self.display_2.blit(self.assets['background'], (0, 0))

            self.screenshake = max(0, self.screenshake - 1)

            if not len(self.enemies):
                self.transition += 1
                if self.transition > 30:
                    # Record time for this level
                    elapsed_level_time = (pygame.time.get_ticks() - self.current_level_start_time) // 1000
                    self.level_times.append(elapsed_level_time)

                    if self.level >= 4:  # Beat all 5 levels
                        self.game_won = True
                    else:
                        self.level += 1
                        self.final_level_reached = self.level
                        self.load_level(self.level)
                        self.score = 0
                        self.level_count += 1
                        self.start_time = pygame.time.get_ticks()
                        self.current_level_start_time = pygame.time.get_ticks()

            if self.transition < 0:
                self.transition += 1

            if self.dead:
                self.dead += 1
                if self.dead >= 10:
                    self.transition = min(30, self.transition + 1)
                if self.dead > 40:
                    self.load_level(self.level)
                    self.score = 0
                    self.total_respawns += 1

            self.scroll[0] += (self.player.rect().centerx - self.display.get_width() / 2 - self.scroll[0]) / 30
            self.scroll[1] += (self.player.rect().centery - self.display.get_height() / 2 - self.scroll[1]) / 30
            render_scroll = (int(self.scroll[0]), int(self.scroll[1]))

            for rect in self.leaf_spawners:
                if random.random() * 49999 < rect.width * rect.height:
                    pos = (rect.x + random.random() + rect.width, rect.y + random.random() * rect.height)
                    self.particles.append(Particle(self, 'leaf', pos, velocity=[-0.1, 0.3], frame=random.randint(0, 20)))

            self.clouds.update()
            self.clouds.render(self.display_2, offset=render_scroll)

            self.tilemap.render(self.display, offset=render_scroll)

            for enemy in self.enemies.copy():
                kill = enemy.update(self.tilemap, (0, 0))
                enemy.render(self.display, offset=render_scroll)
                if kill:
                    self.enemies.remove(enemy)
                    self.score += 1
                    self.total_kills += 1

            if not self.dead:
                self.player.update(self.tilemap, (self.movement[1] - self.movement[0], 0))
                self.player.render(self.display, offset=self.scroll)

            for projectile in self.projectiles.copy():
                projectile[0][0] += projectile[1]
                projectile[2] += 1
                img = self.assets['projectile']
                self.display.blit(img, (projectile[0][0] - img.get_width() / 2 - render_scroll[0], projectile[0][1] - img.get_height() / 2 - render_scroll[1]))
                if self.tilemap.solid_check(projectile[0]):
                    self.projectiles.remove(projectile)
                    for i in range(4):
                        self.sparks.append(Spark(projectile[0], random.random() - 0.5 + (math.pi if projectile[1] > 0 else 0), 2 + random.random()))
                elif projectile[2] > 360:
                    self.projectiles.remove(projectile)
                elif abs(self.player.dashing) < 50:
                    if self.player.rect().collidepoint(projectile[0]):
                        self.projectiles.remove(projectile)
                        self.dead += 1
                        self.sfx['hit'].play()
                        self.screenshake = max(16, self.screenshake)
                        for i in range(30):
                            angle = random.random() * math.pi * 2
                            speed = random.random() * 5
                            self.sparks.append(Spark(self.player.rect().center, angle, 2 + random.random()))
                            self.particles.append(Particle(self, 'particle', self.player.rect().center, velocity=[math.cos(angle + math.pi) * speed * 0.5, math.sin(angle + math.pi) * speed * 0.5], frame=random.randint(0, 7)))

            for spark in self.sparks.copy():
                kill = spark.update()
                spark.render(self.display, offset=render_scroll)
                if kill:
                    self.sparks.remove(spark)

            display_mask = pygame.mask.from_surface(self.display)
            display_sillhouette = display_mask.to_surface(setcolor=(0, 0, 0, 180), unsetcolor=(0, 0, 0, 0))
            for offset in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                self.display_2.blit(display_sillhouette, offset)

            for particle in self.particles.copy():
                kill = particle.update()
                particle.render(self.display, offset=render_scroll)
                if particle.type == 'leaf':
                    particle.pos[0] += math.sin(particle.animation.frame * 0.035) * 0.3
                if kill:
                    self.particles.remove(particle)

            for event in pygame.event.get():
                def write_stats_and_exit():
                    with open("game_summary.txt", "w") as f:
                        for i, t in enumerate(self.level_times):
                            f.write(f"Level {i + 1} time: {t} seconds\n")
                        f.write(f"Total kills: {self.total_kills}\n")
                        f.write(f"Total respawns: {self.total_respawns}\n")
                        f.write(f"Final level reached: {self.final_level_reached}\n")
                        if self.game_won:
                            f.write("Congratulations! You beat the game!\n")
                    pygame.quit()
                    sys.exit()

                if event.type == pygame.QUIT:
                    write_stats_and_exit()
                if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                    write_stats_and_exit()

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_LEFT:
                        self.movement[0] = True
                    if event.key == pygame.K_RIGHT:
                        self.movement[1] = True
                    if event.key == pygame.K_UP:
                        if self.player.jump():
                            self.sfx['jump'].play()
                    if event.key == pygame.K_x:
                        self.player.dash()
                if event.type == pygame.KEYUP:
                    if event.key == pygame.K_LEFT:
                        self.movement[0] = False
                    if event.key == pygame.K_RIGHT:
                        self.movement[1] = False

            if self.transition:
                transition_surf = pygame.Surface(self.display.get_size())
                pygame.draw.circle(transition_surf, (255, 255, 255), (self.display.get_width() // 2, self.display.get_height() // 2), (30 - abs(self.transition)) * 8)
                transition_surf.set_colorkey((255, 255, 255))
                self.display.blit(transition_surf, (0, 0))

            self.display_2.blit(self.display, (0, 0))

            screenshake_offset = (random.random() * self.screenshake - self.screenshake / 2, random.random() * self.screenshake - self.screenshake / 2)
            self.screen.blit(pygame.transform.scale(self.display_2, self.screen.get_size()), screenshake_offset)

            # Timer display (drawn on scaled full-res screen)
            elapsed_ms = pygame.time.get_ticks() - self.start_time
            elapsed_sec = elapsed_ms // 1000
            minutes = elapsed_sec // 60
            seconds = elapsed_sec % 60
            time_str = f'{minutes:02}:{seconds:02}'
            timer_text = self.font.render(f'{time_str}', True, (0, 0, 0))
            self.screen.blit(timer_text, (SCREEN_WIDTH - timer_text.get_width() - 10, 10))

            score_text_1 = self.font.render(f'Enemies killed: {self.score}', True, (0, 0, 0))
            self.screen.blit(score_text_1, (10, 10))
            score_text_2 = self.font.render(f'Enemies alive: {len(self.enemies)}', True, (0, 0, 0))
            self.screen.blit(score_text_2, (10, 30))
            level_text = self.font_H.render(f'LEVEL {self.level_count}', True, (0, 0, 0))
            self.screen.blit(level_text, (SCREEN_WIDTH // 2.2, 10))

            pygame.display.update()
            self.clock.tick(FPS)


if __name__ == "__main__":
    Game().run()