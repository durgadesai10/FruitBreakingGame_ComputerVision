# Fruit Ninja Hand Tracker

This project is a hand tracking game inspired by Fruit Ninja, built using Pygame, OpenCV, and MediaPipe. The objective of the game is to slice fruits by moving your hand across them.

## Table of Contents

- [Installation](#installation)
- [Gameplay Mechanics](#gameplay-mechanics)
- [How to Run the Game](#how-to-run-the-game)
- [Dependencies](#dependencies)
- [License](#license)

## Installation

1. Clone the repository:
   ```
   git clone https://github.com/yourusername/fruit-ninja-hand-tracker.git
   cd fruit-ninja-hand-tracker
   ```

2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

## Gameplay Mechanics

- Use your hand to slice the fruits that appear on the screen.
- Move your hand across the fruit to break it in half.
- The game keeps track of your score based on the number of fruits sliced.

## How to Run the Game

To start the game, run the following command in your terminal:
```
python src/main.py
```

Make sure your webcam is enabled, as the game uses it for hand tracking.

## Dependencies

This project requires the following Python packages:
- Pygame
- OpenCV
- MediaPipe

You can find the complete list of dependencies in the `requirements.txt` file.

## License

This project is licensed under the MIT License. See the LICENSE file for more details.