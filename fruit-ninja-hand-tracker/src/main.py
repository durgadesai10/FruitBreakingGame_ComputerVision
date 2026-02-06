import cv2
import pygame
import random

import sys
from pathlib import Path

# Add src directory to path for imports
sys.path.insert(0, str(Path(__file__).parent))

from game.game_logic import update_game_state
from game.objects import Fruit
from rendering.renderer import draw_circle, update_display
from config import SCREEN_WIDTH, SCREEN_HEIGHT, CIRCLE_RADIUS, FRUIT_COLOR, BACKGROUND_COLOR

def get_hand_position_from_motion(frame, prev_frame):
    """Detect motion in the frame to approximate hand position"""
    if prev_frame is None:
        return None
    
    # Convert to grayscale
    gray_curr = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    gray_prev = cv2.cvtColor(prev_frame, cv2.COLOR_BGR2GRAY)
    
    # Blur to reduce noise
    gray_curr = cv2.GaussianBlur(gray_curr, (21, 21), 0)
    gray_prev = cv2.GaussianBlur(gray_prev, (21, 21), 0)
    
    # Compute difference
    diff = cv2.absdiff(gray_curr, gray_prev)
    
    # Threshold to find motion (lower threshold = more sensitive)
    _, thresh = cv2.threshold(diff, 25, 255, cv2.THRESH_BINARY)
    
    # Dilate to fill small gaps
    thresh = cv2.dilate(thresh, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)), iterations=2)
    
    # Find contours
    contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    
    if contours:
        # Filter contours by area (ignore very small movements)
        valid_contours = [c for c in contours if cv2.contourArea(c) > 100]
        
        if valid_contours:
            # Find largest contour (likely the hand)
            largest = max(valid_contours, key=cv2.contourArea)
            M = cv2.moments(largest)
            
            if M["m00"] > 0:
                cx = int(M["m10"] / M["m00"])
                cy = int(M["m01"] / M["m00"])
                
                # Scale to screen coordinates
                h, w = frame.shape[:2]
                screen_x = int((cx / w) * SCREEN_WIDTH)
                screen_y = int((cy / h) * SCREEN_HEIGHT)
                
                return (screen_x, screen_y)
    
    return None

def main():
    print("Initializing pygame...")
    pygame.init()
    print("Creating display...")
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Fruit Ninja Hand Tracker (Motion Detection)")
    print("Initializing clock and camera...")
    
    clock = pygame.time.Clock()
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("ERROR: Could not open webcam. Make sure your camera is connected and not in use.")
        return
    
    print("Hand tracker ready (using motion detection)!")
    print("Move your hand across the screen to break fruits!")
    print("Or click on fruits with your mouse.")
    
    fruits = [Fruit((random.randint(50, SCREEN_WIDTH-50), random.randint(50, SCREEN_HEIGHT-50)), CIRCLE_RADIUS) for _ in range(3)]
    print("Game ready. Starting main loop...")
    
    running = True
    frame_count = 0
    prev_frame = None
    
    while running:
        ret, frame = cap.read()
        if not ret:
            print("ERROR: Failed to read from camera")
            break
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.MOUSEBUTTONDOWN:
                # Mouse click to break fruit
                mouse_pos = pygame.mouse.get_pos()
                for fruit in fruits:
                    distance = ((fruit.position[0] - mouse_pos[0]) ** 2 + (fruit.position[1] - mouse_pos[1]) ** 2) ** 0.5
                    if distance < fruit.radius:
                        fruit.break_fruit()
        
        # Get hand position from motion detection
        hand_position = get_hand_position_from_motion(frame, prev_frame)
        if hand_position:
            update_game_state(fruits, hand_position)
        
        # Update fruit states (handle breaking animation)
        for fruit in fruits:
            if fruit.is_broken:
                # Add animation timer
                if not hasattr(fruit, 'break_time'):
                    fruit.break_time = 0
                fruit.break_time += 1
                
                # Respawn after 30 frames (0.5 seconds at 60 FPS)
                if fruit.break_time > 30:
                    fruit.position = (random.randint(50, SCREEN_WIDTH-50), random.randint(50, SCREEN_HEIGHT-50))
                    fruit.is_broken = False
                    fruit.break_time = 0
        
        # Draw webcam feed as background
        frame_resized = cv2.resize(frame, (SCREEN_WIDTH, SCREEN_HEIGHT))
        frame_rgb = cv2.cvtColor(frame_resized, cv2.COLOR_BGR2RGB)
        frame_flipped = cv2.flip(frame_rgb, 1)  # Flip horizontally for mirror effect
        
        # Convert to pygame surface
        frame_surface = pygame.image.fromstring(
            frame_flipped.tobytes(),
            frame_flipped.shape[1::-1],
            "RGB"
        )
        
        screen.blit(frame_surface, (0, 0))
        
        # Draw fruits on top of webcam
        for fruit in fruits:
            if fruit.is_broken:
                # Draw breaking animation: two half circles moving apart
                break_progress = fruit.break_time / 30.0  # 0.0 to 1.0
                
                # Left half (moving left)
                left_x = fruit.position[0] - (fruit.radius * break_progress * 2)
                pygame.draw.circle(screen, (255, 100, 100), (int(left_x), int(fruit.position[1])), fruit.radius, 2)
                
                # Right half (moving right)  
                right_x = fruit.position[0] + (fruit.radius * break_progress * 2)
                pygame.draw.circle(screen, (255, 100, 100), (int(right_x), int(fruit.position[1])), fruit.radius, 2)
            else:
                draw_circle(screen, fruit.position, fruit.radius, FRUIT_COLOR)
        
        update_display(screen)
        clock.tick(60)
        
        prev_frame = frame.copy()
        
        frame_count += 1
        if frame_count % 60 == 0:
            print(f"Running... Frame {frame_count}")
    
    print("Cleaning up...")
    cap.release()
    pygame.quit()
    print("Game closed.")

if __name__ == "__main__":
    main()