import cv2
import mediapipe as mp
import pygame
import random
import numpy as np

# Initialize Pygame
pygame.init()

# Game settings with larger proportions
game_width, game_height = 400, 600  # Larger game area
webcam_width = 640  # Larger webcam area for better gesture detection
webcam_height = 600
total_width = game_width + webcam_width

# Create display
screen = pygame.display.set_mode((total_width, game_height))
pygame.display.set_caption("Hand Gesture Snake Game")
clock = pygame.time.Clock()

# Snake settings
snake_pos = [[100, 50]]
snake_dir = 'RIGHT'
change_dir = 'RIGHT'
speed = 8  # Slightly slower for better control
block_size = 20
score = 0

# Food - Fixed food generation logic
def generate_food():
    """Generate food at a random position that aligns with the grid"""
    max_x = (game_width // block_size) - 1
    max_y = (game_height // block_size) - 1
    return [random.randint(0, max_x) * block_size,
            random.randint(0, max_y) * block_size]

food = generate_food()

# Hand detection with better settings
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.5
)
mp_drawing = mp.solutions.drawing_utils
cap = cv2.VideoCapture(0)

# Set webcam resolution
cap.set(cv2.CAP_PROP_FRAME_WIDTH, webcam_width)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, webcam_height)

def draw_snake(surface, snake_pos):
    """Draw the snake on the game surface"""
    for i, pos in enumerate(snake_pos):
        if i == 0:  # Head
            # Draw snake head as a circle for better distinction
            center_x = pos[0] + block_size // 2
            center_y = pos[1] + block_size // 2
            pygame.draw.circle(surface, (0, 255, 0), (center_x, center_y), block_size // 2)
            pygame.draw.circle(surface, (0, 200, 0), (center_x, center_y), block_size // 2, 2)
            
            # Draw eyes on snake head
            eye_size = 3
            pygame.draw.circle(surface, (255, 255, 255), 
                             (center_x - 5, center_y - 3), eye_size)
            pygame.draw.circle(surface, (255, 255, 255), 
                             (center_x + 5, center_y - 3), eye_size)
            pygame.draw.circle(surface, (0, 0, 0), 
                             (center_x - 5, center_y - 3), 1)
            pygame.draw.circle(surface, (0, 0, 0), 
                             (center_x + 5, center_y - 3), 1)
        else:  # Body
            # Body segments get slightly darker as they go back
            green_intensity = max(100, 255 - (i * 10))
            color = (0, green_intensity, 0)
            pygame.draw.rect(surface, color, pygame.Rect(pos[0], pos[1], block_size, block_size))
            pygame.draw.rect(surface, (0, green_intensity - 50, 0), 
                           pygame.Rect(pos[0], pos[1], block_size, block_size), 1)

def draw_food(surface, food_pos):
    """Draw the food on the game surface"""
    # Draw food as a red circle (apple-like)
    center_x = food_pos[0] + block_size // 2
    center_y = food_pos[1] + block_size // 2
    pygame.draw.circle(surface, (255, 0, 0), (center_x, center_y), block_size // 2)
    pygame.draw.circle(surface, (200, 0, 0), (center_x, center_y), block_size // 2, 2)
    
    # Add a small stem to make it look like an apple
    pygame.draw.rect(surface, (0, 150, 0), 
                    pygame.Rect(center_x - 2, center_y - block_size // 2, 4, 6))

def draw_score(surface, score, snake_length):
    """Draw the score and snake length on the game surface"""
    font = pygame.font.Font(None, 28)
    score_text = font.render(f'Score: {score}', True, (255, 255, 255))
    length_text = font.render(f'Length: {snake_length}', True, (255, 255, 255))
    surface.blit(score_text, (10, 10))
    surface.blit(length_text, (10, 40))

def game_over():
    """Clean up and exit"""
    cap.release()
    cv2.destroyAllWindows()
    pygame.quit()
    quit()

def get_direction(thumb_x, thumb_y, index_x, index_y):
    """Determine direction based on thumb and index finger positions"""
    dx = index_x - thumb_x
    dy = index_y - thumb_y
    
    # Require minimum movement to avoid jittery controls
    min_movement = 30
    if abs(dx) < min_movement and abs(dy) < min_movement:
        return None
    
    if abs(dx) > abs(dy):
        return 'RIGHT' if dx > 0 else 'LEFT'
    else:
        return 'DOWN' if dy > 0 else 'UP'

def check_food_collision(snake_head, food_pos):
    """Check if snake head collides with food"""
    # Check if snake head is within the food area (more forgiving collision)
    head_rect = pygame.Rect(snake_head[0], snake_head[1], block_size, block_size)
    food_rect = pygame.Rect(food_pos[0], food_pos[1], block_size, block_size)
    return head_rect.colliderect(food_rect)

def check_self_collision(snake_pos):
    """Check if snake collides with itself"""
    return snake_pos[0] in snake_pos[1:]

# Game loop
running = True
while running:
    # Handle Pygame events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_q:
                running = False

    # Capture webcam frame
    ret, frame = cap.read()
    if not ret:
        print("Failed to capture frame")
        continue
    
    # Flip frame horizontally for mirror effect
    frame = cv2.flip(frame, 1)
    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    
    # Process hand detection
    results = hands.process(frame_rgb)
    
    # Draw hand landmarks if detected
    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            mp_drawing.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
            
            # Get thumb and index finger positions
            h, w, _ = frame.shape
            thumb_x = int(hand_landmarks.landmark[4].x * w)
            thumb_y = int(hand_landmarks.landmark[4].y * h)
            index_x = int(hand_landmarks.landmark[8].x * w)
            index_y = int(hand_landmarks.landmark[8].y * h)
            
            # Draw circles on fingertips for visual feedback
            cv2.circle(frame, (thumb_x, thumb_y), 10, (255, 0, 0), -1)
            cv2.circle(frame, (index_x, index_y), 10, (0, 255, 0), -1)
            
            # Get direction from gesture
            direction = get_direction(thumb_x, thumb_y, index_x, index_y)
            if direction:
                change_dir = direction
                
                # Display current direction and game stats on webcam
                cv2.putText(frame, f'Direction: {direction}', (10, 30), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
                cv2.putText(frame, f'Score: {score}', (10, 60), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
                cv2.putText(frame, f'Length: {len(snake_pos)}', (10, 90), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

    # Update snake direction (prevent immediate reversal)
    if change_dir == 'UP' and snake_dir != 'DOWN':
        snake_dir = 'UP'
    elif change_dir == 'DOWN' and snake_dir != 'UP':
        snake_dir = 'DOWN'
    elif change_dir == 'LEFT' and snake_dir != 'RIGHT':
        snake_dir = 'LEFT'
    elif change_dir == 'RIGHT' and snake_dir != 'LEFT':
        snake_dir = 'RIGHT'

    # Move snake
    head_x, head_y = snake_pos[0]
    if snake_dir == 'UP':
        new_head = [head_x, (head_y - block_size) % game_height]
    elif snake_dir == 'DOWN':
        new_head = [head_x, (head_y + block_size) % game_height]
    elif snake_dir == 'LEFT':
        new_head = [(head_x - block_size) % game_width, head_y]
    elif snake_dir == 'RIGHT':
        new_head = [(head_x + block_size) % game_width, head_y]
    
    snake_pos.insert(0, new_head)

    # Check food collision and handle snake growth
    if check_food_collision(snake_pos[0], food):
        # Snake ate food - increase score and grow snake
        score += 10
        print(f"Food eaten! Score: {score}, Snake length: {len(snake_pos) + 1}")
        
        # Generate new food position
        attempts = 0
        while attempts < 100:  # Prevent infinite loop
            new_food = generate_food()
            # Make sure food doesn't spawn on any part of the snake
            if new_food not in snake_pos:
                food = new_food
                break
            attempts += 1
        
        # Don't remove tail - this makes the snake grow
        snake_grew = True
    else:
        # No food eaten - remove tail to maintain snake length
        snake_pos.pop()
        snake_grew = False

    # Check self collision
    if check_self_collision(snake_pos):
        print(f"Game Over! Final Score: {score}, Snake Length: {len(snake_pos)}")
        # Show game over screen for a moment
        font = pygame.font.Font(None, 48)
        game_over_text = font.render("GAME OVER!", True, (255, 0, 0))
        final_score_text = font.render(f"Final Score: {score}", True, (255, 255, 255))
        game_surface.blit(game_over_text, (game_width // 2 - 120, game_height // 2 - 50))
        game_surface.blit(final_score_text, (game_width // 2 - 100, game_height // 2))
        screen.blit(game_surface, (0, 0))
        pygame.display.flip()
        pygame.time.wait(2000)  # Wait 2 seconds
        running = False

    # Clear screen
    screen.fill((0, 0, 0))

    # Draw game area
    game_surface = pygame.Surface((game_width, game_height))
    game_surface.fill((20, 20, 20))  # Dark gray background
    
    # Draw game elements
    draw_snake(game_surface, snake_pos)
    draw_food(game_surface, food)
    draw_score(game_surface, score, len(snake_pos))
    
    # Draw game border
    pygame.draw.rect(game_surface, (255, 255, 255), 
                    pygame.Rect(0, 0, game_width, game_height), 2)

    # Blit game surface to main screen
    screen.blit(game_surface, (0, 0))

    # Convert webcam frame to pygame surface and display
    frame_surface = pygame.surfarray.make_surface(frame.swapaxes(0, 1))
    # Resize webcam frame to fit the display area
    frame_surface = pygame.transform.scale(frame_surface, (webcam_width, webcam_height))
    screen.blit(frame_surface, (game_width, 0))

    # Add real-time stats display on webcam area
    font = pygame.font.Font(None, 24)
    
    # Game statistics
    stats = [
        f"CURRENT GAME STATS:",
        f"Score: {score}",
        f"Snake Length: {len(snake_pos)}",
        f"Food Position: ({food[0]//block_size}, {food[1]//block_size})",
        "",
        "CONTROLS:",
        "Point index finger relative",
        "to thumb position to move",
        "🔴 Red = Food (+10 points)",
        "🟢 Green = Snake",
        "Snake grows when eating!",
        "Press Q to quit"
    ]
    
    for i, stat in enumerate(stats):
        color = (0, 255, 0) if "Score:" in stat or "Length:" in stat else (255, 255, 255)
        text = font.render(stat, True, color)
        screen.blit(text, (game_width + 10, 20 + i * 22))

    # Update display
    pygame.display.flip()
    clock.tick(speed)

# Clean up
game_over()