import pygame
import math
import random
import sys
import array
import asyncio  # Requerido por Pygbag para el entorno web/móvil

# Dimensiones de pantalla adaptadas
WIDTH, HEIGHT = 1024, 600
FPS = 60
GROUND_Y = HEIGHT - 110  # Ajustado para dejar espacio a la interfaz de botones táctiles

# CONFIGURACIÓN DE TIEMPO
LEVEL_DURATION_SEC = 180
TOTAL_GAME_TIME_SEC = 540

# TEMÁTICAS DE NIVEL
LEVEL_THEMES = [
    {
        "bg": (245, 235, 220),
        "staff": (60, 40, 30),
        "ground": (140, 110, 80),
        "player": (220, 70, 40),
        "name": "NIVEL 1: CAMPOS ARMÓNICOS"
    },
    {
        "bg": (20, 35, 60),
        "staff": (100, 180, 255),
        "ground": (40, 60, 90),
        "player": (30, 200, 220),
        "name": "NIVEL 2: NOCHE DE NEÓN"
    },
    {
        "bg": (25, 15, 25),
        "staff": (200, 50, 50),
        "ground": (60, 20, 30),
        "player": (180, 40, 200),
        "name": "NIVEL 3: ABISMO RESONANTE"
    }
]

COLOR_TRUMPET = (210, 160, 20)
COLOR_SPIDER = (70, 15, 90)
COLOR_SHARP = (20, 150, 50)
COLOR_FLAT = (200, 30, 50)
COLOR_HUD = (240, 240, 240)
COLOR_BLANCA = (30, 120, 230)
COLOR_BTN_BG = (180, 180, 180)

pygame.init()
pygame.font.init()

AUDIO_FREQ = 22050
AUDIO_AVAILABLE = False
try:
    pygame.mixer.init(frequency=AUDIO_FREQ, size=-16, channels=1, buffer=512)
    AUDIO_AVAILABLE = True
except Exception as e:
    print(f"Aviso: Audio no disponible ({e}). Modo silencioso.")

def play_tone(freq, duration=0.2, volume=0.3):
    if not AUDIO_AVAILABLE: return
    try:
        n_samples = int(AUDIO_FREQ * duration)
        buf = array.array('h', [0] * n_samples)
        max_amp = 32767 * volume
        for i in range(n_samples):
            t = float(i) / AUDIO_FREQ
            envelope = max(0.0, 1.0 - (i / n_samples))
            val = int(math.sin(2.0 * math.pi * freq * t) * max_amp * envelope)
            buf[i] = val
        sound = pygame.mixer.Sound(buffer=buf)
        sound.play()
    except Exception: pass

def play_white_noise_explosion(duration=0.25, volume=0.4):
    if not AUDIO_AVAILABLE: return
    try:
        n_samples = int(AUDIO_FREQ * duration)
        buf = array.array('h', [0] * n_samples)
        max_amp = 32767 * volume
        for i in range(n_samples):
            envelope = max(0.0, 1.0 - (i / n_samples))
            val = int(random.uniform(-1.0, 1.0) * max_amp * envelope)
            buf[i] = val
        sound = pygame.mixer.Sound(buffer=buf)
        sound.play()
    except Exception: pass

def play_boss_ugly_sound():
    if not AUDIO_AVAILABLE: return
    try:
        n_samples = int(AUDIO_FREQ * 0.25)
        buf = array.array('h', [0] * n_samples)
        for i in range(n_samples):
            val = 24000 if (i % 7 < 3) else -24000
            buf[i] = val
        pygame.mixer.Sound(buffer=buf).play()
    except Exception: pass

def play_pew():
    if not AUDIO_AVAILABLE: return
    try:
        n_samples = int(AUDIO_FREQ * 0.08)
        buf = array.array('h', [0] * n_samples)
        for i in range(n_samples):
            t = float(i) / AUDIO_FREQ
            freq = max(100, 600 - (i * 4))
            val = int(math.sin(2.0 * math.pi * freq * t) * 8000)
            buf[i] = val
        pygame.mixer.Sound(buffer=buf).play()
    except Exception: pass

STAFF_BOTTOM_Y = GROUND_Y - 90
STAFF_STEP = 14 

NOTES_DICT = {
    "DO": (130.81, STAFF_BOTTOM_Y + STAFF_STEP * 1.0, True),
    "RE": (146.83, STAFF_BOTTOM_Y + STAFF_STEP * 0.5, False),
    "MI": (164.81, STAFF_BOTTOM_Y - STAFF_STEP * 0.0, False),
    "FA": (174.61, STAFF_BOTTOM_Y - STAFF_STEP * 0.5, False),
    "SOL": (196.00, STAFF_BOTTOM_Y - STAFF_STEP * 1.0, False),
    "LA": (220.00, STAFF_BOTTOM_Y - STAFF_STEP * 1.5, False),
    "SI": (246.94, STAFF_BOTTOM_Y - STAFF_STEP * 2.0, False),
    "DO+": (261.63, STAFF_BOTTOM_Y - STAFF_STEP * 2.5, False),
    "RE+": (293.66, STAFF_BOTTOM_Y - STAFF_STEP * 3.0, False),
    "MI+": (329.63, STAFF_BOTTOM_Y - STAFF_STEP * 3.5, False),
    "FA+": (349.23, STAFF_BOTTOM_Y - STAFF_STEP * 4.0, False),
    "SOL+": (392.00, STAFF_BOTTOM_Y - STAFF_STEP * 4.5, False),
    "LA+": (440.00, STAFF_BOTTOM_Y - STAFF_STEP * 5.0, False),
    "SI+": (493.88, STAFF_BOTTOM_Y - STAFF_STEP * 5.5, False),
    "DO++": (523.25, STAFF_BOTTOM_Y - STAFF_STEP * 6.0, True)
}

SONGS = [
    [("MI","NEGRA"), ("MI","NEGRA"), ("FA","NEGRA"), ("SOL","NEGRA"), ("SOL","NEGRA"), ("FA","NEGRA"), ("MI","NEGRA"), ("RE","NEGRA"), ("DO","NEGRA"), ("DO","NEGRA"), ("RE","NEGRA"), ("MI","NEGRA"), ("MI","BLANCA"), ("RE","NEGRA"), ("RE", "REDONDA")],
    [("MI+","NEGRA"), ("RE+","NEGRA"), ("MI+","NEGRA"), ("RE+","NEGRA"), ("MI+","NEGRA"), ("SI","NEGRA"), ("RE+","NEGRA"), ("DO+","NEGRA"), ("LA","REDONDA")],
    [("DO","NEGRA"), ("DO","NEGRA"), ("SOL","NEGRA"), ("SOL","NEGRA"), ("LA","NEGRA"), ("LA","NEGRA"), ("SOL","BLANCA"), ("FA","NEGRA"), ("FA","NEGRA"), ("MI","NEGRA"), ("MI","NEGRA"), ("RE","NEGRA"), ("RE","NEGRA"), ("DO","BLANCA")]
]

# BOTONES TÁCTILES VIRTUALES
BTN_LEFT = pygame.Rect(20, HEIGHT - 75, 70, 65)
BTN_RIGHT = pygame.Rect(100, HEIGHT - 75, 70, 65)
BTN_CROUCH = pygame.Rect(180, HEIGHT - 75, 70, 65)
BTN_JUMP = pygame.Rect(WIDTH - 250, HEIGHT - 75, 75, 65)
BTN_SHARP = pygame.Rect(WIDTH - 165, HEIGHT - 75, 70, 65)
BTN_FLAT = pygame.Rect(WIDTH - 85, HEIGHT - 75, 70, 65)

def draw_touch_ui(screen, font):
    buttons = [
        (BTN_LEFT, "◄"), (BTN_RIGHT, "►"), (BTN_CROUCH, "▼"),
        (BTN_JUMP, "SALTAR"), (BTN_SHARP, "#"), (BTN_FLAT, "b")
    ]
    for rect, label in buttons:
        pygame.draw.rect(screen, COLOR_BTN_BG, rect, border_radius=8)
        pygame.draw.rect(screen, (0, 0, 0), rect, width=2, border_radius=8)
        txt = font.render(label, True, (0, 0, 0))
        screen.blit(txt, txt.get_rect(center=rect.center))

class NoteExplosion(pygame.sprite.Sprite):
    def __init__(self, x, y, color):
        super().__init__()
        self.particles = []
        for _ in range(12):
            angle = random.uniform(0, math.pi * 2)
            speed = random.uniform(2, 6)
            self.particles.append([x, y, math.cos(angle) * speed, math.sin(angle) * speed, random.randint(12, 20)])
        self.color = color
        self.image = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        self.rect = self.image.get_rect()

    def update(self):
        alive = False
        self.image.fill((0, 0, 0, 0))
        for p in self.particles:
            if p[4] > 0:
                p[0] += p[2]
                p[1] += p[3]
                p[4] -= 1
                alive = True
                pygame.draw.circle(self.image, self.color, (int(p[0]), int(p[1])), max(1, p[4] // 3))
        if not alive:
            self.kill()

class MassiveExplosion(pygame.sprite.Sprite):
    def __init__(self, x, y, radius):
        super().__init__()
        self.radius = radius
        self.current_radius = 10
        self.image = pygame.Surface((radius * 2, radius * 2), pygame.SRCALPHA)
        self.rect = self.image.get_rect(center=(x, y))
        self.timer = 0
        play_white_noise_explosion(0.3, 0.5)

    def update(self):
        self.timer += 1
        self.current_radius += 12
        self.image.fill((0, 0, 0, 0))
        alpha = max(0, 255 - (self.timer * 20))
        pygame.draw.circle(self.image, (255, 100, 0, alpha), (self.radius, self.radius), min(self.current_radius, self.radius))
        pygame.draw.circle(self.image, (255, 255, 0, alpha // 2), (self.radius, self.radius), min(self.current_radius // 2, self.radius))
        if self.timer > 15:
            self.kill()

class Timmy(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((44, 55), pygame.SRCALPHA)
        self.rect = self.image.get_rect(midbottom=(120, GROUND_Y))
        self.vel_y = 0
        self.jump_count = 0
        self.lives = 25
        self.score_times = 0.0
        self.ammo_sharps = 120
        self.ammo_flats = 40
        self.weapon_level = 1
        self.is_crouching = False
        self.color = LEVEL_THEMES[0]["player"]
        self._draw_character()

    def set_level_color(self, level_idx):
        idx = min(level_idx, len(LEVEL_THEMES) - 1)
        self.color = LEVEL_THEMES[idx]["player"]

    def _draw_character(self):
        self.image.fill((0, 0, 0, 0))
        h_offset = 18 if self.is_crouching else 0
        skin_color = (195, 125, 80)
        pygame.draw.ellipse(self.image, (30, 100, 200), (6, 2 + h_offset, 30, 10))
        pygame.draw.polygon(self.image, (30, 100, 200), [(32, 8 + h_offset), (42, 12 + h_offset), (32, 15 + h_offset)])
        pygame.draw.circle(self.image, skin_color, (22, 18 + h_offset), 12)
        pygame.draw.line(self.image, (0, 0, 0), (13, 12 + h_offset), (19, 15 + h_offset), 2)
        pygame.draw.line(self.image, (0, 0, 0), (31, 12 + h_offset), (25, 15 + h_offset), 2)
        pygame.draw.circle(self.image, (0, 0, 0), (17, 17 + h_offset), 2)
        pygame.draw.circle(self.image, (0, 0, 0), (27, 17 + h_offset), 2)
        if not self.is_crouching:
            pygame.draw.rect(self.image, (220, 50, 200), (10, 18, 24, 8), border_radius=2)
            pygame.draw.rect(self.image, self.color, (12, 26, 20, 18), border_radius=3)
            pygame.draw.line(self.image, (180, 50, 30), (20, 30), (30, 32), 4)
            pygame.draw.rect(self.image, COLOR_TRUMPET, (26, 28, 12, 5))
            pygame.draw.polygon(self.image, COLOR_TRUMPET, [(38, 25), (44, 21), (44, 35), (38, 31)])
            pygame.draw.rect(self.image, (40, 40, 50), (14, 44, 5, 8))
            pygame.draw.rect(self.image, (20, 20, 20), (13, 50, 7, 4))
            pygame.draw.rect(self.image, (40, 40, 50), (25, 44, 5, 8))
            pygame.draw.rect(self.image, (20, 20, 20), (24, 50, 7, 4))
        else:
            pygame.draw.rect(self.image, self.color, (10, 30, 24, 14), border_radius=3)
            pygame.draw.rect(self.image, COLOR_TRUMPET, (26, 32, 12, 5))
            pygame.draw.polygon(self.image, COLOR_TRUMPET, [(38, 29), (44, 25), (44, 39), (38, 35)])

    def crouch(self, state):
        if self.is_crouching != state:
            self.is_crouching = state
            bottom = self.rect.bottom
            if self.is_crouching:
                self.image = pygame.Surface((44, 45), pygame.SRCALPHA)
            else:
                self.image = pygame.Surface((44, 55), pygame.SRCALPHA)
            self.rect = self.image.get_rect(midbottom=(self.rect.centerx, bottom))
            self._draw_character()

    def jump(self):
        if self.jump_count < 2 and not self.is_crouching:
            self.vel_y = -16
            self.jump_count += 1
            play_tone(150, 0.05, 0.2)

    def update(self, move_left=False, move_right=False):
        self._draw_character()
        keys = pygame.key.get_pressed()
        speed = 3 if self.is_crouching else 6
        if keys[pygame.K_LEFT] or keys[pygame.K_a] or move_left:
            self.rect.x -= speed
        if keys[pygame.K_RIGHT] or keys[pygame.K_d] or move_right:
            self.rect.x += speed
        
        self.vel_y += 0.8
        self.rect.y += self.vel_y
        if self.rect.bottom >= GROUND_Y:
            self.rect.bottom = GROUND_Y
            self.vel_y = 0
            self.jump_count = 0  
        
        self.rect.clamp_ip(pygame.display.get_surface().get_rect())

    def evolve_weapon_check(self):
        new_level = int(self.score_times // 30) + 1
        if new_level > self.weapon_level:
            self.weapon_level = new_level
            self.ammo_sharps += 35

class Projectile(pygame.sprite.Sprite):
    def __init__(self, x, y, p_type="SHARP", level=1):
        super().__init__()
        self.p_type = p_type
        self.level = level
        self.image = pygame.Surface((24, 24), pygame.SRCALPHA)
        self.rect = self.image.get_rect(center=(x, y))
        font = pygame.font.Font(None, 28)
        if p_type == "SHARP":
            self.vx = 10 + (level * 1.5)
            self.vy = 0
            txt = font.render("#", True, COLOR_SHARP)
            self.image.blit(txt, (4, 0))
        elif p_type == "FLAT_GRANADE":
            self.vx = 8
            self.vy = -10
            txt = font.render("b", True, COLOR_FLAT)
            self.image.blit(txt, (4, 0))

    def update(self):
        if self.p_type == "SHARP":
            self.rect.x += self.vx
        elif self.p_type == "FLAT_GRANADE":
            self.rect.x += self.vx
            self.vy += 0.5
            self.rect.y += self.vy
        if self.rect.left > WIDTH or self.rect.bottom > GROUND_Y + 50:
            self.kill()

class EnemyBullet(pygame.sprite.Sprite):
    def __init__(self, x, y, vx, vy, color=(160, 0, 180)):
        super().__init__()
        self.image = pygame.Surface((16, 16), pygame.SRCALPHA)
        pygame.draw.circle(self.image, color, (8, 8), 7)
        pygame.draw.circle(self.image, (255, 255, 255), (8, 8), 3)
        self.rect = self.image.get_rect(center=(x, y))
        self.vx = vx
        self.vy = vy

    def update(self):
        self.rect.x += self.vx
        self.rect.y += self.vy
        if self.rect.right < 0 or self.rect.left > WIDTH or self.rect.top < 0 or self.rect.bottom > HEIGHT:
            self.kill()

class ItemNote(pygame.sprite.Sprite):
    def __init__(self, note_key, figure_type, diff_multiplier):
        super().__init__()
        self.note_name = note_key
        self.freq, self.target_y, self.has_ledger = NOTES_DICT[note_key]
        self.type = figure_type
        if self.type == "REDONDA":
            self.sound_duration = 0.8
            self.value = 40
            self.color = (200, 160, 0)
        elif self.type == "BLANCA":
            self.sound_duration = 0.4
            self.value = 20
            self.color = COLOR_BLANCA
        else:
            self.sound_duration = 0.2
            self.value = 10
            self.color = (240, 240, 240)
        self.image = pygame.Surface((44, 44), pygame.SRCALPHA)
        self.rect = self.image.get_rect(x=WIDTH + random.randint(10, 60), centery=self.target_y)
        self.speed = 1.2 * diff_multiplier
        self._render()

    def _render(self):
        if self.type == "REDONDA":
            pygame.draw.ellipse(self.image, self.color, (6, 14, 18, 12), 3)
        elif self.type == "BLANCA":
            pygame.draw.ellipse(self.image, self.color, (8, 16, 14, 10), 3)
            pygame.draw.line(self.image, self.color, (21, 2), (21, 21), 2)
        else:
            pygame.draw.ellipse(self.image, self.color, (8, 16, 14, 10))
            pygame.draw.line(self.image, self.color, (21, 2), (21, 21), 2)
        if self.has_ledger:
            pygame.draw.line(self.image, (200, 200, 200), (2, 21), (28, 21), 2)
        font = pygame.font.Font(None, 14)
        txt = font.render(self.note_name.replace("+", ""), True, (255, 255, 255))
        self.image.blit(txt, (4, 28))

    def update(self):
        self.rect.x -= self.speed
        if self.rect.right < 0:
            self.kill()

class ClefBox(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((40, 40), pygame.SRCALPHA)
        self.anim = 0
        self.rect = self.image.get_rect(x=WIDTH + 50, y=GROUND_Y - 60)
        self.hp = 2

    def update(self):
        self.anim += 0.1
        self.image.fill((0, 0, 0, 0))
        pulse = int(math.sin(self.anim) * 2)
        pygame.draw.rect(self.image, (255, 215, 0), (0, 0, 40, 40), border_radius=8)
        pygame.draw.rect(self.image, (255, 255, 255), (4, 4, 32, 32), border_radius=4)
        pygame.draw.rect(self.image, (200, 150, 0), (0, 0, 40, 40), width=3, border_radius=8)
        font = pygame.font.Font(None, 34 + pulse)
        txt = font.render("?", True, (180, 20, 20))
        self.image.blit(txt, (12 - pulse // 2, 4))
        self.rect.x -= 2
        if self.rect.right < 0:
            self.kill()

class SilenceBomb(pygame.sprite.Sprite):
    def __init__(self, diff_multiplier):
        super().__init__()
        self.image = pygame.Surface((32, 32), pygame.SRCALPHA)
        pygame.draw.circle(self.image, (50, 50, 50), (16, 16), 14)
        font = pygame.font.Font(None, 28)
        txt = font.render("?", True, (255, 255, 255))
        self.image.blit(txt, (8, 4))
        self.rect = self.image.get_rect(x=WIDTH + random.randint(20, 100), y=GROUND_Y - random.randint(40, 140))
        self.speed = 2.2 * diff_multiplier

    def update(self):
        self.rect.x -= self.speed
        if self.rect.right < 0:
            self.kill()

class SpiderEnemy(pygame.sprite.Sprite):
    def __init__(self, target_player, diff_multiplier):
        super().__init__()
        self.target = target_player
        self.image = pygame.Surface((46, 36), pygame.SRCALPHA)
        self.rect = self.image.get_rect(x=WIDTH + random.randint(20, 100), y=GROUND_Y - 36)
        self.base_speed = (random.uniform(1.95, 3.38)) * diff_multiplier
        self.hp = 2
        self.wobble_timer = random.uniform(0, math.pi * 2)
        self._draw_spider()

    def _draw_spider(self):
        self.image.fill((0, 0, 0, 0))
        pygame.draw.ellipse(self.image, COLOR_SPIDER, (10, 8, 26, 20))
        for px in range(12, 34, 4):
            pygame.draw.line(self.image, (40, 0, 50), (px, 6), (px, 10), 2)
        for ox in [14, 18, 22, 26]:
            pygame.draw.circle(self.image, (255, 50, 0), (ox, 13), 2)
            pygame.draw.circle(self.image, (255, 255, 255), (ox, 13), 1)
        pygame.draw.lines(self.image, COLOR_SPIDER, False, [(12, 18), (2, 4), (0, 24)], 3)
        pygame.draw.lines(self.image, COLOR_SPIDER, False, [(32, 18), (42, 4), (44, 24)], 3)

    def update(self):
        self.wobble_timer += 0.15
        dx = self.target.rect.x - self.rect.x
        dy = self.target.rect.y - self.rect.y
        dist = math.hypot(dx, dy)
        if dist != 0:
            self.rect.x += (dx / dist) * self.base_speed
            self.rect.y += (dy / dist) * (self.base_speed * 0.4) + math.sin(self.wobble_timer) * 1.5
        if self.rect.bottom >= GROUND_Y:
            self.rect.bottom = GROUND_Y
        if self.rect.right < 0:
            self.kill()

class LevelBoss(pygame.sprite.Sprite):
    def __init__(self, enemy_bullets_group, level_num=1):
        super().__init__()
        self.level_num = level_num
        self.image = pygame.Surface((120, 100), pygame.SRCALPHA)
        self.rect = self.image.get_rect(x=WIDTH - 150, y=GROUND_Y - 100)
        self.max_hp = 180 + level_num * 120
        self.hp = self.max_hp
        self.enemy_bullets = enemy_bullets_group
        self.shoot_timer = 0
        self._draw_boss()

    def _draw_boss(self):
        self.image.fill((0, 0, 0, 0))
        boss_colors = [(180, 50, 20), (50, 120, 200), (90, 20, 100)]
        color = boss_colors[(self.level_num - 1) % len(boss_colors)]
        pygame.draw.ellipse(self.image, color, (10, 20, 100, 70))
        for ox in [30, 60, 90]:
            pygame.draw.circle(self.image, (255, 255, 255), (ox, 45), 8)
            pygame.draw.circle(self.image, (255, 0, 0), (ox, 45), 4)
        pygame.draw.rect(self.image, (100, 100, 100), (10, 0, 100, 8))
        hp_w = int(100 * (self.hp / self.max_hp))
        pygame.draw.rect(self.image, (200, 0, 0), (10, 0, max(0, hp_w), 8))

    def update(self):
        self.rect.y = (GROUND_Y - 100) + math.sin(pygame.time.get_ticks() * 0.003) * 20
        self.shoot_timer += 1
        if self.shoot_timer >= max(40, 100 - self.level_num * 20):
            self.shoot_timer = 0
            play_boss_ugly_sound()
            for angle in [-0.2, 0.0, 0.2]:
                vx = -4.5 * math.cos(angle)
                vy = 4.5 * math.sin(angle)
                bullet = EnemyBullet(self.rect.left, self.rect.centery, vx, vy, color=(200, 50, 50))
                self.enemy_bullets.add(bullet)

class BossMonstruoFinal(pygame.sprite.Sprite):
    def __init__(self, enemy_bullets_group):
        super().__init__()
        self.image = pygame.Surface((200, 240), pygame.SRCALPHA)
        self.rect = self.image.get_rect(midbottom=(WIDTH - 160, GROUND_Y))
        self.hp = 1200
        self.max_hp = 1200
        self.enemy_bullets = enemy_bullets_group
        self.attack_timer = 0
        self.spiral_angle = 0
        self._draw_boss()

    def _draw_boss(self):
        self.image.fill((0, 0, 0, 0))
        pygame.draw.ellipse(self.image, (120, 10, 40), (30, 70, 140, 140))
        for px in range(35, 165, 10):
            pygame.draw.line(self.image, (30, 0, 10), (px, 60), (px, 80), 3)
        pygame.draw.polygon(self.image, (40, 0, 15), [(40, 70), (10, 10), (60, 50)])
        pygame.draw.polygon(self.image, (40, 0, 15), [(160, 70), (190, 10), (140, 50)])
        pygame.draw.circle(self.image, (120, 10, 40), (100, 70), 50)
        pygame.draw.circle(self.image, (255, 255, 255), (85, 60), 14)
        pygame.draw.circle(self.image, (255, 0, 0), (85, 60), 6)
        pygame.draw.circle(self.image, (255, 255, 255), (115, 60), 14)
        pygame.draw.circle(self.image, (255, 0, 0), (115, 60), 6)
        pygame.draw.polygon(self.image, (20, 0, 10), [(50, 95), (150, 95), (100, 145)])
        for dx in range(60, 140, 10):
            pygame.draw.polygon(self.image, (255, 255, 255), [(dx, 95), (dx+5, 110), (dx+10, 95)])

    def update(self):
        self.rect.y = (GROUND_Y - 240) + math.sin(pygame.time.get_ticks() * 0.005) * 35
        self.attack_timer += 1
        if self.attack_timer % 6 == 0:
            self.spiral_angle += 0.5
        if self.attack_timer % 18 == 0:
            play_boss_ugly_sound()
            for factor in [1, -1, 0]:
                vx = math.cos(self.spiral_angle * factor if factor != 0 else self.spiral_angle) * 6.0
                vy = math.sin(self.spiral_angle * factor if factor != 0 else self.spiral_angle) * 6.0
                b = EnemyBullet(self.rect.centerx - 40, self.rect.centery, vx, vy, color=(255, 20, 0))
                self.enemy_bullets.add(b)

async def main():
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("LA NOTA OCULTA - Mobile Edition")
    clock = pygame.time.Clock()
    
    timmy = Timmy()
    all_sprites = pygame.sprite.Group(timmy)
    projectiles = pygame.sprite.Group()
    enemy_bullets = pygame.sprite.Group()
    items = pygame.sprite.Group()
    enemies = pygame.sprite.Group()
    clef_boxes = pygame.sprite.Group()
    silence_bombs = pygame.sprite.Group()
    explosions = pygame.sprite.Group()
    
    void_gaps = []
    gap_x1 = random.randint(250, 450)
    gap_x2 = random.randint(550, 750)
    void_gaps.append((gap_x1, gap_x1 + 80))
    void_gaps.append((gap_x2, gap_x2 + 80))
    
    start_ticks = pygame.time.get_ticks()
    current_level = 1
    boss_active = False
    active_boss = None
    level_bosses_defeated = 0
    game_over = False
    victory = False
    is_paused = False
    
    spawn_enemy_timer = 0
    spawn_item_timer = 0
    spawn_bomb_timer = 0
    song_idx = 0
    note_in_song_idx = 0
    
    font_hud = pygame.font.Font(None, 26)
    font_boss = pygame.font.Font(None, 34)
    font_big = pygame.font.Font(None, 54)
    font_btn = pygame.font.Font(None, 22)

    # Estado táctil
    touch_left = False
    touch_right = False

    running = True
    while running:
        clock.tick(FPS)
        touch_left = False
        touch_right = False

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                if event.key == pygame.K_p:
                    is_paused = not is_paused
                if game_over or victory:
                    if event.key == pygame.K_r:
                        await main()
                        return
                    elif event.key == pygame.K_q:
                        running = False

                if not game_over and not victory and not is_paused:
                    if event.key in (pygame.K_SPACE, pygame.K_w, pygame.K_UP):
                        timmy.jump()
                    elif event.key in (pygame.K_s, pygame.K_DOWN):
                        timmy.crouch(True)
                    elif event.key in (pygame.K_j, pygame.K_z):
                        if timmy.ammo_sharps > 0:
                            p = Projectile(timmy.rect.right, timmy.rect.centery, "SHARP", timmy.weapon_level)
                            all_sprites.add(p)
                            projectiles.add(p)
                            timmy.ammo_sharps -= 1
                            play_pew()
                    elif event.key in (pygame.K_k, pygame.K_x):
                        if timmy.ammo_flats > 0:
                            p = Projectile(timmy.rect.right, timmy.rect.centery, "FLAT_GRANADE")
                            all_sprites.add(p)
                            projectiles.add(p)
                            timmy.ammo_flats -= 1
                            play_pew()

            elif event.type == pygame.KEYUP:
                if event.key in (pygame.K_s, pygame.K_DOWN):
                    timmy.crouch(False)

            # Control Táctil
            elif event.type == pygame.MOUSEBUTTONDOWN or event.type == pygame.FINGERDOWN:
                pos = pygame.mouse.get_pos()
                if game_over or victory:
                    await main()
                    return

                if BTN_JUMP.collidepoint(pos):
                    timmy.jump()
                elif BTN_CROUCH.collidepoint(pos):
                    timmy.crouch(True)
                elif BTN_SHARP.collidepoint(pos):
                    if timmy.ammo_sharps > 0:
                        p = Projectile(timmy.rect.right, timmy.rect.centery, "SHARP", timmy.weapon_level)
                        all_sprites.add(p)
                        projectiles.add(p)
                        timmy.ammo_sharps -= 1
                        play_pew()
                elif BTN_FLAT.collidepoint(pos):
                    if timmy.ammo_flats > 0:
                        p = Projectile(timmy.rect.right, timmy.rect.centery, "FLAT_GRANADE")
                        all_sprites.add(p)
                        projectiles.add(p)
                        timmy.ammo_flats -= 1
                        play_pew()

            elif event.type == pygame.MOUSEBUTTONUP or event.type == pygame.FINGERUP:
                timmy.crouch(False)

        # Pulsación continua en pantalla para movimiento
        mouse_pressed = pygame.mouse.get_pressed()[0]
        if mouse_pressed:
            m_pos = pygame.mouse.get_pos()
            if BTN_LEFT.collidepoint(m_pos):
                touch_left = True
            elif BTN_RIGHT.collidepoint(m_pos):
                touch_right = True

        if not game_over and not victory and not is_paused:
            elapsed_sec = (pygame.time.get_ticks() - start_ticks) / 1000
            target_level = min(3, int(elapsed_sec // LEVEL_DURATION_SEC) + 1)
            if target_level != current_level:
                current_level = target_level
                song_idx = current_level - 1
                timmy.set_level_color(song_idx)

            diff_multiplier = 1.0 + (0.15 * (elapsed_sec / 60))
            level_time = elapsed_sec % LEVEL_DURATION_SEC

            if level_time >= (LEVEL_DURATION_SEC - 40) and not boss_active and level_bosses_defeated < current_level:
                boss_active = True
                if current_level < 3:
                    active_boss = LevelBoss(enemy_bullets, level_num=current_level)
                else:
                    active_boss = BossMonstruoFinal(enemy_bullets)
                all_sprites.add(active_boss)

            if not boss_active:
                spawn_enemy_timer += 1
                spawn_item_timer += 1
                spawn_bomb_timer += 1

                if spawn_enemy_timer >= max(10, int(32 / diff_multiplier)):
                    spider = SpiderEnemy(timmy, diff_multiplier)
                    all_sprites.add(spider)
                    enemies.add(spider)
                    spawn_enemy_timer = 0

                if spawn_bomb_timer >= max(60, int(180 / diff_multiplier)):
                    s_bomb = SilenceBomb(diff_multiplier)
                    all_sprites.add(s_bomb)
                    silence_bombs.add(s_bomb)
                    spawn_bomb_timer = 0

                if spawn_item_timer >= 45:
                    current_song = SONGS[song_idx]
                    note_key, figure_type = current_song[note_in_song_idx]
                    note_in_song_idx = (note_in_song_idx + 1) % len(current_song)
                    note = ItemNote(note_key, figure_type, diff_multiplier)
                    all_sprites.add(note)
                    items.add(note)

                    if random.random() < 0.30:
                        clef = ClefBox()
                        all_sprites.add(clef)
                        clef_boxes.add(clef)
                    spawn_item_timer = 0

            all_sprites.update(move_left=touch_left, move_right=touch_right)
            silence_bombs.update()
            enemy_bullets.update()
            explosions.update()

            # Caída en fosos
            in_void = False
            for start_x, end_x in void_gaps:
                if start_x <= timmy.rect.centerx <= end_x and timmy.rect.bottom >= GROUND_Y - 5:
                    in_void = True
                    break
            if in_void:
                timmy.vel_y += 1.8
                timmy.rect.y += timmy.vel_y
                if timmy.rect.top > HEIGHT:
                    timmy.lives = 0
                    game_over = True

            # Recolección de notas
            for note in items:
                if timmy.rect.colliderect(note.rect):
                    play_tone(note.freq, note.sound_duration, 0.4)
                    timmy.score_times += note.value
                    if note.type == "REDONDA":
                        timmy.lives = min(25, timmy.lives + 3)
                    elif note.type == "BLANCA":
                        timmy.lives = min(25, timmy.lives + 1)
                    timmy.evolve_weapon_check()
                    exp = NoteExplosion(note.rect.centerx, note.rect.centery, note.color)
                    all_sprites.add(exp)
                    note.kill()

            # Disparos y proyectiles
            for p in projectiles:
                for enemy in pygame.sprite.spritecollide(p, enemies, False):
                    enemy.hp -= 1
                    p.kill()
                    if enemy.hp <= 0:
                        play_white_noise_explosion(0.15, 0.3)
                        enemy.kill()
                    break

                if p.p_type == "FLAT_GRANADE" and p.rect.bottom >= GROUND_Y - 20:
                    boss_radius = 200
                    mega_exp = MassiveExplosion(p.rect.centerx, GROUND_Y, boss_radius)
                    explosions.add(mega_exp)
                    for en in enemies:
                        if math.hypot(en.rect.centerx - p.rect.centerx, en.rect.centery - GROUND_Y) <= boss_radius:
                            en.kill()
                    if active_boss and math.hypot(active_boss.rect.centerx - p.rect.centerx, active_boss.rect.centery - GROUND_Y) <= boss_radius:
                        active_boss.hp -= 150
                        if active_boss.hp <= 0:
                            active_boss.kill()
                            boss_active = False
                            level_bosses_defeated += 1
                            if current_level == 3:
                                victory = True
                    p.kill()

                for clef in pygame.sprite.spritecollide(p, clef_boxes, False):
                    clef.hp -= 1
                    p.kill()
                    if clef.hp <= 0:
                        clef.kill()
                        timmy.ammo_sharps += 40
                        timmy.ammo_flats += 15
                        timmy.lives = min(25, timmy.lives + 5)

                if active_boss and p.rect.colliderect(active_boss.rect):
                    damage = (6 * p.level) if p.p_type == "SHARP" else 20
                    active_boss.hp -= damage
                    p.kill()
                    if active_boss.hp <= 0:
                        active_boss.kill()
                        boss_active = False
                        level_bosses_defeated += 1
                        if current_level == 3:
                            victory = True

            # Colisiones del jugador
            if pygame.sprite.spritecollide(timmy, enemies, True) or \
               pygame.sprite.spritecollide(timmy, enemy_bullets, True) or \
               pygame.sprite.spritecollide(timmy, silence_bombs, True):
                timmy.lives -= 5
                if timmy.lives <= 0 and not game_over:
                    timmy.lives = 0
                    game_over = True

        # Renderizado
        theme = LEVEL_THEMES[current_level - 1]
        screen.fill(theme["bg"])

        for i in range(5):
            y = STAFF_BOTTOM_Y - (i * STAFF_STEP)
            pygame.draw.line(screen, theme["staff"], (0, y), (WIDTH, y), 2)

        current_draw_x = 0
        for start_x, end_x in sorted(void_gaps):
            if start_x > current_draw_x:
                pygame.draw.rect(screen, theme["ground"], (current_draw_x, GROUND_Y, start_x - current_draw_x, HEIGHT - GROUND_Y))
            current_draw_x = end_x
        if current_draw_x < WIDTH:
            pygame.draw.rect(screen, theme["ground"], (current_draw_x, GROUND_Y, WIDTH - current_draw_x, HEIGHT - GROUND_Y))

        all_sprites.draw(screen)
        silence_bombs.draw(screen)
        enemy_bullets.draw(screen)
        explosions.draw(screen)

        # HUD
        for i in range(25):
            x = 25 + (i * 16)
            y = 30
            color = (220, 40, 40) if i < timmy.lives else (80, 80, 80)
            pygame.draw.circle(screen, color, (x, y), 5)

        txt_score = font_hud.render(f"PUNTOS: {int(timmy.score_times)} | {theme['name']} | ARMA Lvl: {timmy.weapon_level}", True, COLOR_HUD)
        txt_ammo = font_hud.render(f"SOSTENIDOS (#): {timmy.ammo_sharps} | BEMOLES (b): {timmy.ammo_flats}", True, COLOR_HUD)
        screen.blit(txt_score, (20, 48))
        screen.blit(txt_ammo, (20, 70))

        time_left = max(0, int(TOTAL_GAME_TIME_SEC - elapsed_sec))
        txt_timer = font_hud.render(f"TIEMPO: {time_left // 60:02d}:{time_left % 60:02d}", True, (255, 180, 40))
        screen.blit(txt_timer, (WIDTH - 180, 20))

        if boss_active and active_boss and active_boss.alive():
            boss_name = f"JEFE NIVEL {current_level}" if current_level < 3 else "SHEMHAMPHORASH (JEFE FINAL)"
            txt_boss_name = font_boss.render(boss_name, True, (255, 60, 60))
            screen.blit(txt_boss_name, (WIDTH // 2 - txt_boss_name.get_width() // 2, 10))
            pygame.draw.rect(screen, (100, 100, 100), (WIDTH // 2 - 150, 38, 300, 14))
            pygame.draw.rect(screen, (200, 0, 0), (WIDTH // 2 - 150, 38, max(0, int(300 * (active_boss.hp / active_boss.max_hp))), 14))

        draw_touch_ui(screen, font_btn)

        if victory or game_over:
            overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 160))
            screen.blit(overlay, (0, 0))
            txt_title = font_big.render("¡VICTORIA COMPLETA!" if victory else "¡JUEGO TERMINADO!", True, (80, 255, 100) if victory else (255, 60, 60))
            screen.blit(txt_title, (WIDTH // 2 - txt_title.get_width() // 2, HEIGHT // 2 - 50))
            txt_restart = font_boss.render("Toca la pantalla para reiniciar", True, (255, 255, 255))
            screen.blit(txt_restart, (WIDTH // 2 - txt_restart.get_width() // 2, HEIGHT // 2 + 20))

        pygame.display.flip()
        await asyncio.sleep(0)  # Cede el control al bucle del navegador

    pygame.quit()

asyncio.run(main())