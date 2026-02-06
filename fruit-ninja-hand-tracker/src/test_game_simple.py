import cv2
import pygame
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from game.objects import Fruit
from rendering.renderer import draw_circle, update_display
from config import SCREEN_WIDTH, SCREEN_HEIGHT, CIRCLE_RADIUS, FRUIT_COLOR, BACKGROUND_COLOR

def main():
    try:
        print("Step 1: Initializing pygame...")
        pygame.init()
        print("Step 2: Creating display...")
        screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Fruit Ninja - Simple Test (No Hand Tracking)")
        print("Step 3: Display created! Window should be visible...")
        
        clock = pygame.time.Clock()
        print("Step 4: Creating fruit objects...")
        fruits = [Fruit((random.randint(50, SCREEN_WIDTH-50), random.randint(50, SCREEN_HEIGHT-50)), CIRCLE_RADIUS) for _ in range(3)]
        
        print("Step 5: Starting main game loop...")
        print("Controls: Click near red circles to break them. Close window to quit.")
        
        running = True
        frame_count = 0
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    print("Quit event received")
                    running = False
                if event.type == pygame.MOUSEBUTTONDOWN:
                    mouse_pos = pygame.mouse.get_pos()
                    for fruit in fruits:
                        distance = ((fruit.position[0] - mouse_pos[0]) ** 2 + (fruit.position[1] - mouse_pos[1]) ** 2) ** 0.5
                        if distance < fruit.radius:
                            fruit.break_fruit()
            
            for fruit in fruits:
                if fruit.is_broken:
                    fruit.position = (random.randint(50, SCREEN_WIDTH-50), random.randint(50, SCREEN_HEIGHT-50))
                    fruit.is_broken = False
            
            screen.fill(BACKGROUND_COLOR)
            for fruit in fruits:
                if not fruit.is_broken:
                    draw_circle(screen, fruit.position, fruit.radius, FRUIT_COLOR)
            
            update_display(screen)
            clock.tick(60)
            
            frame_count += 1
            if frame_count % 300 == 0:
                print(f"Running... Frame {frame_count}")
        
        print("Step 6: Cleaning up...")
        pygame.quit()
        print("Game closed successfully!")
    except Exception as e:
        print(f"\n*** ERROR OCCURRED ***")
        print(f"Error: {e}")
        import traceback
        print("\nFull traceback:")
        traceback.print_exc()
        try:
            pygame.quit()
        except:
            pass

if __name__ == "__main__":
    main()
