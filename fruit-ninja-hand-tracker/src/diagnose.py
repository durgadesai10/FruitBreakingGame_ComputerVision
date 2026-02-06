import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

print("1. Testing basic imports...")
import cv2
print("   ✓ cv2 loaded")

import pygame
print("   ✓ pygame loaded")

import random
print("   ✓ random loaded")

print("2. Testing game imports...")
from game.game_logic import update_game_state
print("   ✓ game_logic loaded")

from game.objects import Fruit
print("   ✓ objects loaded")

from rendering.renderer import draw_circle, update_display
print("   ✓ renderer loaded")

from config import SCREEN_WIDTH, SCREEN_HEIGHT, CIRCLE_RADIUS, FRUIT_COLOR, BACKGROUND_COLOR
print("   ✓ config loaded")

print("3. Testing hand_tracking import (this will trigger mediapipe)...")
from hand_tracking import tracker
print("   ✓ tracker module loaded (no mediapipe yet)")

print("4. All imports successful! Starting pygame...")
pygame.init()
print("   ✓ pygame initialized")

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
print("   ✓ window created")

print("5. Now initializing hand tracker (this loads mediapipe)...")
hands = tracker.initialize_tracker()
print("   ✓ hand tracker initialized")

print("\nSUCCESS! All components loaded. You can now run: python src/main.py")
pygame.quit()
