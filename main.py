import pygame
import random
#gello
pygame.init()

screen = pygame.display.set_mode((600, 800))
pygame.display.set_caption("Space destroyer")
clock = pygame.time.Clock()

pygame.font.init()
score_font = pygame.font.SysFont("Arial", 30)
game_over_font = pygame.font.SysFont("Arial", 60)

bg = pygame.image.load("bg.jpg")
bg = pygame.transform.scale(bg, (600, 800))

enemy_img = pygame.image.load("enemy.png")
enemy_img = pygame.transform.scale(enemy_img, (100, 100))

player_img = pygame.image.load("player.png")
player_img = pygame.transform.scale(player_img, (100, 100))

blast_img = pygame.image.load("blast.png")
blast_img = pygame.transform.scale(blast_img, (100, 100))

num_enemies = 2
enemy_x = []
enemy_y = []
enemy_speed = 5

for i in range(num_enemies):
    enemy_x.append(random.randint(0, 500))
    enemy_y.append(random.randint(-300, -100))

player_x = 250
player_y = 600
score = 0

blast_x = 0
blast_y = 0
shooting = False
game_over = False

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    if not game_over:
        keys = pygame.key.get_pressed()
        if keys[pygame.K_a] and player_x > 0:
            player_x -= 7
        if keys[pygame.K_d] and player_x < 500:
            player_x += 7
            
        if keys[pygame.K_SPACE] and not shooting:
            shooting = True
            blast_x = player_x
            blast_y = player_y - 30

        if shooting:
            blast_y -= 12
            if blast_y < -50:
                shooting = False

        for i in range(num_enemies):
            enemy_y[i] += enemy_speed

            if shooting:
                if (blast_x + 100 > enemy_x[i] and blast_x < enemy_x[i] + 100 and
                    blast_y + 100 > enemy_y[i] and blast_y < enemy_y[i] + 100):
                    score += 1
                    shooting = False
                    enemy_y[i] = -100
                    enemy_x[i] = random.randint(0, 500)

            if enemy_y[i] >= 600:
                game_over = True

        screen.blit(bg, (0, 0))
        
        if shooting:
            screen.blit(blast_img, (blast_x, blast_y))
            
        for i in range(num_enemies):
            screen.blit(enemy_img, (enemy_x[i], enemy_y[i]))
            
        screen.blit(player_img, (player_x, player_y))
        
        score_text = score_font.render(f"Score: {score}", True, (255, 255, 255))
        screen.blit(score_text, (20, 20))

    else:
        screen.fill((0, 0, 0))
        
        lost_text = game_over_font.render("You lost!", True, (255, 0, 0))
        final_score_text = score_font.render(f"Your Score: {score}", True, (255, 255, 255))
        
        screen.blit(lost_text, (300 - lost_text.get_width() // 2, 350))
        screen.blit(final_score_text, (300 - final_score_text.get_width() // 2, 430))

    clock.tick(60)
    pygame.display.flip()

pygame.quit()