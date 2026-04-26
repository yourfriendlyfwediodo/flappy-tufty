from badgeware import run
import random

# Game constants
WIDTH = 160
HEIGHT = 120
TERRAIN_HEIGHT = 16
GRAVITY = 0.12
JUMP_STRENGTH = -2.2
PIPE_SPEED = 0.8
PIPE_WIDTH = 20
GAP_SIZE = 55
BIRD_SIZE = 8

# Colors
SKY_BLUE = color.rgb(135, 206, 235)
WHITE = color.rgb(255, 255, 255)
GREEN = color.rgb(34, 139, 34)
DARK_GREEN = color.rgb(0, 100, 0)
YELLOW = color.rgb(255, 255, 0)
BLACK = color.rgb(0, 0, 0)
ORANGE = color.rgb(255, 165, 0)
BROWN = color.rgb(139, 69, 19)

# Game state
STATE_START = 0
STATE_PLAYING = 1
STATE_GAMEOVER = 2

state = STATE_START
bird_y = (HEIGHT - TERRAIN_HEIGHT) // 2
bird_dy = 0
pipes = []
score = 0
terrain_offset = 0

def reset_game():
    global bird_y, bird_dy, pipes, score
    bird_y = (HEIGHT - TERRAIN_HEIGHT) // 2
    bird_dy = 0
    score = 0
    pipes = []
    # Spawn first pipe
    spawn_pipe(WIDTH + 50)

def spawn_pipe(x):
    # Ensure gap is above the terrain and below the top of screen
    gap_y = random.randint(20, HEIGHT - TERRAIN_HEIGHT - 20 - GAP_SIZE)
    pipes.append({"x": x, "gap_y": gap_y, "passed": False})

def draw_bird(x, y):
    # Procedural pixel-art bird
    # Body (Yellow)
    screen.pen = YELLOW
    screen.rectangle(int(x), int(y), 8, 6)
    # Wing (White)
    screen.pen = WHITE
    screen.rectangle(int(x), int(y) + 2, 4, 3)
    # Eye (Black)
    screen.pen = BLACK
    screen.rectangle(int(x) + 5, int(y) + 1, 1, 1)
    # Beak (Orange)
    screen.pen = ORANGE
    screen.rectangle(int(x) + 7, int(y) + 3, 2, 2)

def draw_terrain(offset):
    # Dirt base
    screen.pen = BROWN
    screen.rectangle(0, HEIGHT - TERRAIN_HEIGHT, WIDTH, TERRAIN_HEIGHT)
    # Grass top
    screen.pen = DARK_GREEN
    screen.rectangle(0, HEIGHT - TERRAIN_HEIGHT, WIDTH, 3)
    
    # Scrolling grass details
    screen.pen = GREEN
    for i in range(-20, WIDTH + 20, 15):
        x_pos = int(i - offset)
        if -10 < x_pos < WIDTH:
            screen.rectangle(x_pos, HEIGHT - TERRAIN_HEIGHT, 5, 3)

def update():
    global state, bird_y, bird_dy, pipes, score, terrain_offset

    if state == STATE_START:
        terrain_offset = (terrain_offset + PIPE_SPEED) % 15
        
        if io.BUTTON_B in io.pressed:
            reset_game()
            state = STATE_PLAYING
            
        screen.pen = SKY_BLUE
        screen.clear()
        
        draw_terrain(terrain_offset)
        draw_bird(WIDTH // 4, bird_y)
        
        screen.pen = BLACK
        screen.text("FLAPPY TUFTY", 35, 30)
        screen.text("Press B to Flap", 35, 80)

    elif state == STATE_PLAYING:
        terrain_offset = (terrain_offset + PIPE_SPEED) % 15
        
        # Physics
        bird_dy += GRAVITY
        bird_y += bird_dy

        if io.BUTTON_B in io.pressed:
            bird_dy = JUMP_STRENGTH

        # Ceiling bounce (don't die, just cap Y)
        if bird_y < 0:
            bird_y = 0
            bird_dy = 0

        # Pipe movement
        for pipe in pipes:
            pipe["x"] -= PIPE_SPEED

        # Remove off-screen pipes and spawn new ones
        if pipes and pipes[0]["x"] < -PIPE_WIDTH:
            pipes.pop(0)
            spawn_pipe(WIDTH)

        # Collision detection
        bird_rect = (WIDTH // 4, int(bird_y), BIRD_SIZE, 6)
        
        # Floor collision (Terrain)
        if bird_y > HEIGHT - TERRAIN_HEIGHT - 6:
            bird_y = HEIGHT - TERRAIN_HEIGHT - 6
            state = STATE_GAMEOVER

        for pipe in pipes:
            # Top pipe rect
            if (bird_rect[0] + bird_rect[2] > pipe["x"] and 
                bird_rect[0] < pipe["x"] + PIPE_WIDTH and 
                bird_rect[1] < pipe["gap_y"]):
                state = STATE_GAMEOVER
            
            # Bottom pipe rect
            if (bird_rect[0] + bird_rect[2] > pipe["x"] and 
                bird_rect[0] < pipe["x"] + PIPE_WIDTH and 
                bird_rect[1] + bird_rect[3] > pipe["gap_y"] + GAP_SIZE):
                state = STATE_GAMEOVER

            # Score
            if not pipe["passed"] and pipe["x"] < WIDTH // 4:
                pipe["passed"] = True
                score += 1

        # Drawing
        screen.pen = SKY_BLUE
        screen.clear()
        
        for pipe in pipes:
            screen.pen = GREEN
            # Top pipe
            screen.rectangle(int(pipe["x"]), 0, PIPE_WIDTH, pipe["gap_y"])
            # Bottom pipe
            bottom_pipe_y = pipe["gap_y"] + GAP_SIZE
            screen.rectangle(int(pipe["x"]), bottom_pipe_y, PIPE_WIDTH, HEIGHT - TERRAIN_HEIGHT - bottom_pipe_y)

        draw_terrain(terrain_offset)
        draw_bird(WIDTH // 4, bird_y)
        
        screen.pen = WHITE
        screen.text(str(score), 75, 10)

    elif state == STATE_GAMEOVER:
        if io.BUTTON_B in io.pressed:
            state = STATE_START
            
        screen.pen = SKY_BLUE
        screen.clear()
        
        # Draw the last frame of pipes and terrain so it looks like you crashed
        for pipe in pipes:
            screen.pen = GREEN
            screen.rectangle(int(pipe["x"]), 0, PIPE_WIDTH, pipe["gap_y"])
            bottom_pipe_y = pipe["gap_y"] + GAP_SIZE
            if bottom_pipe_y < HEIGHT - TERRAIN_HEIGHT:
                screen.rectangle(int(pipe["x"]), bottom_pipe_y, PIPE_WIDTH, HEIGHT - TERRAIN_HEIGHT - bottom_pipe_y)
                
        draw_terrain(terrain_offset)
        draw_bird(WIDTH // 4, bird_y)
        
        screen.pen = BLACK
        screen.text("GAME OVER", 45, 40)
        screen.text(f"Score: {score}", 60, 60)
        screen.text("Press B to Restart", 25, 90)

    return None

run(update)
