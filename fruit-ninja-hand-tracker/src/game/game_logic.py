def update_game_state(fruits, hand_position):
    for fruit in fruits:
        if check_collision(fruit, hand_position):
            fruit.break_fruit()

def check_collision(fruit, hand_position):
    distance = ((fruit.position[0] - hand_position[0]) ** 2 + (fruit.position[1] - hand_position[1]) ** 2) ** 0.5
    return distance < fruit.radius