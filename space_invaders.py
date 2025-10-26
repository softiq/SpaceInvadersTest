import pygame
import sys
import random

# Initialize Pygame
pygame.init()

# Screen settings
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Space Invaders")

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)

# Clock
clock = pygame.time.Clock()
FPS = 60

# Game variables
score = 0
game_over = False


def create_player_sprite():
    """Create player ship sprite resembling original"""
    sprite = pygame.Surface((40, 30), pygame.SRCALPHA)
    pixels = [
        "                                        ",
        "                   XX                   ",
        "                  XXXX                  ",
        "                  XXXX                  ",
        "                 XXXXXX                 ",
        "                XXXXXXXX                ",
        "               XXXXXXXXXX               ",
        "              XXXXXXXXXXXX              ",
        "             XXXXXXXXXXXXXX             ",
        "            XXXXXXXXXXXXXXXX            ",
        "           XXXXXXXXXXXXXXXXXX           ",
        "          XXXXXXXXXXXXXXXXXXXX          ",
        "         XXXXXXXXXXXXXXXXXXXXXX         ",
        "        XXXXXXXXXXXXXXXXXXXXXXXX        ",
        "       XXXXXXXXXXXXXXXXXXXXXXXXXX       ",
        "      XXXXXXXXXXXXXXXXXXXXXXXXXXXX      ",
        "     XXXXXXXXXXXXXXXXXXXXXXXXXXXXXX     ",
        "    XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX    ",
        "   XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX   ",
        "  XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX  ",
        " XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX ",
        "XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX",
        "XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX",
        "XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX",
        "XX  XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX  XX",
        "XX  XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX  XX",
        "XX  XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX  XX",
        "    XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX    ",
        "    XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX    ",
        "    XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX    ",
    ]
    for y, row in enumerate(pixels):
        for x, pixel in enumerate(row):
            if pixel == 'X':
                sprite.set_at((x, y), GREEN)
    return sprite


def create_alien_sprite():
    """Create alien sprite resembling original Space Invaders"""
    sprite = pygame.Surface((32, 24), pygame.SRCALPHA)
    pixels = [
        "      XXXX    XXXX      ",
        "       XXXX  XXXX       ",
        "      XXXXXXXXXXXXXXX   ",
        "     XXXXXXXXXXXXXXXXX  ",
        "    XXXXXXXXXXXXXXXXXXX ",
        "   XXXXXXXXXXXXXXXXXXXXX",
        "   XX  XXX  XXX  XXX  XX",
        "   XXXXXXXXXXXXXXXXXXXXX",
        "     XX XX XX XX XX     ",
        "    XX  XX XX XX  XX    ",
        "   XX            XX     ",
        "  XX              XX    ",
    ]
    for y, row in enumerate(pixels):
        for x, pixel in enumerate(row):
            if pixel == 'X':
                sprite.set_at((x, y), WHITE)
    return sprite


def create_bullet_sprite():
    """Create bullet sprite"""
    sprite = pygame.Surface((4, 12), pygame.SRCALPHA)
    sprite.fill(WHITE)
    return sprite


class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = create_player_sprite()
        self.rect = self.image.get_rect()
        self.rect.centerx = SCREEN_WIDTH // 2
        self.rect.bottom = SCREEN_HEIGHT - 20
        self.speed = 5

    def update(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and self.rect.left > 0:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT] and self.rect.right < SCREEN_WIDTH:
            self.rect.x += self.speed


class Bullet(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = create_bullet_sprite()
        self.rect = self.image.get_rect()
        self.rect.centerx = x
        self.rect.bottom = y
        self.speed = 7

    def update(self):
        self.rect.y -= self.speed
        if self.rect.bottom < 0:
            self.kill()


class Alien(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = create_alien_sprite()
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

    def update(self):
        pass


class AlienSwarm:
    def __init__(self):
        self.aliens = pygame.sprite.Group()
        self.direction = 1
        self.speed = 1
        self.move_down = False
        self.create_swarm()

    def create_swarm(self):
        rows = 5
        cols = 11
        start_x = 100
        start_y = 80
        spacing_x = 50
        spacing_y = 45

        for row in range(rows):
            for col in range(cols):
                x = start_x + col * spacing_x
                y = start_y + row * spacing_y
                alien = Alien(x, y)
                self.aliens.add(alien)

    def update(self):
        # Move aliens
        if self.move_down:
            for alien in self.aliens:
                alien.rect.y += 20
            self.direction *= -1
            self.move_down = False
        else:
            for alien in self.aliens:
                alien.rect.x += self.speed * self.direction

        # Check if aliens hit the edge
        for alien in self.aliens:
            if alien.rect.right >= SCREEN_WIDTH - 10 or alien.rect.left <= 10:
                self.move_down = True
                break

    def draw(self, surface):
        self.aliens.draw(surface)


def main():
    global score, game_over

    # Create sprite groups
    all_sprites = pygame.sprite.Group()
    bullets = pygame.sprite.Group()

    # Create player
    player = Player()
    all_sprites.add(player)

    # Create alien swarm
    alien_swarm = AlienSwarm()

    # Font for score
    font = pygame.font.Font(None, 36)

    running = True
    while running:
        clock.tick(FPS)

        # Event handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE and not game_over:
                    # Shoot bullet
                    bullet = Bullet(player.rect.centerx, player.rect.top)
                    bullets.add(bullet)
                    all_sprites.add(bullet)
                if event.key == pygame.K_r and game_over:
                    # Restart game
                    game_over = False
                    score = 0
                    bullets.empty()
                    alien_swarm = AlienSwarm()

        if not game_over:
            # Update
            player.update()
            bullets.update()
            alien_swarm.update()

            # Check collisions
            for bullet in bullets:
                hit_aliens = pygame.sprite.spritecollide(bullet, alien_swarm.aliens, True)
                if hit_aliens:
                    bullet.kill()
                    score += 10

            # Check if all aliens are destroyed
            if len(alien_swarm.aliens) == 0:
                alien_swarm = AlienSwarm()
                score += 100

            # Check if aliens reached the player
            for alien in alien_swarm.aliens:
                if alien.rect.bottom >= player.rect.top:
                    game_over = True

        # Draw
        screen.fill(BLACK)
        all_sprites.draw(screen)
        alien_swarm.draw(screen)

        # Draw score
        score_text = font.render(f"Score: {score}", True, WHITE)
        screen.blit(score_text, (10, 10))

        # Draw game over
        if game_over:
            game_over_text = font.render("GAME OVER! Press R to restart", True, RED)
            text_rect = game_over_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
            screen.blit(game_over_text, text_rect)

        pygame.display.flip()

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
