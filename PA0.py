import pygame, sys, random

# -------------------------
# Config / Constantes
# -------------------------
DEFAULT_BALL_SPEED = 7   # Cambiar para crear conflictos (Task 5)
PLAYER_WIDTH = 200       # Task 1: paddle más ancho
PLAYER_HEIGHT = 15

# -------------------------
# Funciones del juego
# -------------------------
def ball_movement():
    """
    Handles the movement of the ball and collision detection with the player and screen boundaries.
    """
    global ball_speed_x, ball_speed_y, score, start, hit_sound, lives

    # Mover la bola
    ball.x += ball_speed_x
    ball.y += ball_speed_y

    # Iniciar movimiento cuando se presiona espacio
    if start and ball_speed_x == 0 and ball_speed_y == 0:
        ball_speed_x = DEFAULT_BALL_SPEED * random.choice((1, -1))
        ball_speed_y = DEFAULT_BALL_SPEED * random.choice((1, -1))

    # Colisión con la paleta
    if ball.colliderect(player):
        if abs(ball.bottom - player.top) < 10 and ball_speed_y > 0:
            score += 1
            ball_speed_y *= -1
            ball.top = player.top - ball.height

            # Task 5: aumentar velocidad cada golpe
            if ball_speed_y > 0:
                ball_speed_y += 1
            else:
                ball_speed_y -= 1
            if ball_speed_x > 0:
                ball_speed_x += 1
            else:
                ball_speed_x -= 1

            # Task 6: reproducir sonido
            if hit_sound:
                try:
                    hit_sound.play()
                except Exception:
                    pass

    # Rebote con borde superior
    if ball.top <= 0:
        ball_speed_y *= -1

    # Rebote con bordes laterales
    if ball.left <= 0 or ball.right >= screen_width:
        ball_speed_x *= -1

    # Bola se va por abajo → perder vida
    if ball.bottom > screen_height:
        restart()

def player_movement():
    """Mueve la paleta y evita que salga de la pantalla."""
    player.x += player_speed
    if player.left <= 0:
        player.left = 0
    if player.right >= screen_width:
        player.right = screen_width

def restart():
    """Reinicia la posición de la bola y resta una vida."""
    global ball_speed_x, ball_speed_y, start, lives, score
    ball.center = (screen_width / 2, screen_height / 2)
    ball_speed_y, ball_speed_x = 0, 0
    start = False
    lives -= 1
    if lives <= 0:
        score = 0
        lives = 3

# -------------------------
# Inicialización general
# -------------------------
pygame.mixer.pre_init(44100, -16, 1, 1024)
pygame.init()
clock = pygame.time.Clock()

# Ventana
screen_width = 500
screen_height = 500
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption('Pong Mejorado')

# Colores
bg_colors = [pygame.Color('grey12'), pygame.Color('navy'),
             pygame.Color('darkgreen'), pygame.Color('maroon'),
             pygame.Color('black')]
bg_color = bg_colors[0]
light_grey = pygame.Color('grey83')
ball_color = pygame.Color('red')

# Objetos
ball = pygame.Rect(screen_width / 2 - 15, screen_height / 2 - 15, 30, 30)
player = pygame.Rect(int(screen_width/2 - PLAYER_WIDTH/2),
                     screen_height - 30, PLAYER_WIDTH, PLAYER_HEIGHT)

# Variables de juego
ball_speed_x = 0
ball_speed_y = 0
player_speed = 0
score = 0
lives = 3
start = False

# Fuente
basic_font = pygame.font.Font('freesansbold.ttf', 32)


# -------------------------
# Main game loop
# -------------------------
# Task 4: tu nombre real aquí
name = "Amanda Z Rivas"

while True:
    # Eventos
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                player_speed -= 6
            if event.key == pygame.K_RIGHT:
                player_speed += 6
            if event.key == pygame.K_SPACE:
                start = True
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_LEFT:
                player_speed += 6
            if event.key == pygame.K_RIGHT:
                player_speed -= 6

    # Lógica
    ball_movement()
    player_movement()

    # BONUS: cambiar color de fondo cada 5 puntos
    bg_color = bg_colors[(score // 5) % len(bg_colors)]

    # Visuales
    screen.fill(bg_color)
    pygame.draw.rect(screen, light_grey, player)
    pygame.draw.ellipse(screen, ball_color, ball)

    # Score y vidas
    player_text = basic_font.render(f'Score: {score}', False, light_grey)
    lives_text = basic_font.render(f'Lives: {lives}', False, light_grey)
    name_text = basic_font.render(f'Player: {name}', False, light_grey)

    screen.blit(player_text, (screen_width/2 - 60, 10))
    screen.blit(lives_text, (10, 10))
    screen.blit(name_text, (10, 50))

    # Update
    pygame.display.flip()
    clock.tick(60)
