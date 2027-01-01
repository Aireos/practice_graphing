import matplotlib.pyplot as plt
from pynput import keyboard
import random

# Store the snake as a list of (x, y) coordinates, starting at (0, 0)
snake = [(0, 0)]
x_movement = 1
y_movement = 0
apple_x = 5
apple_y = 5

def on_press(key):
    global x_movement, y_movement
    try:
        # Prevent moving directly backward into yourself and stop diagonal movement
        if key.char == 'a' and x_movement != 1:    # left
            x_movement, y_movement = -1, 0
        elif key.char == 'd' and x_movement != -1: # right
            x_movement, y_movement = 1, 0
        elif key.char == 'w' and y_movement != -1: # up
            x_movement, y_movement = 0, 1
        elif key.char == 's' and y_movement != 1:  # down
            x_movement, y_movement = 0, -1
        elif key.char == 'q':                      # quit
            return False
    except AttributeError:
        pass

listener = keyboard.Listener(on_press=on_press)
listener.start()

plt.ion()
fig, ax = plt.subplots()

while listener.running:
    # Calculate new head position
    head_x, head_y = snake[0]
    new_head = (head_x + x_movement, head_y + y_movement)

    # Check wall collision OR self-collision
    if (
        new_head[0] > 20 or new_head[0] < -20 or
        new_head[1] > 20 or new_head[1] < -20 or
        new_head in snake
    ):
        snake = [(0, 0)]
        x_movement, y_movement = 1, 0
    else:
        # Add the new head to the front of the snake
        snake.insert(0, new_head)

        # Check if the snake ate the apple
        if new_head == (apple_x, apple_y):
            apple_x = random.randint(-20, 20)
            apple_y = random.randint(-20, 20)
            # Don't pop the tail so the snake grows by 1!
        else:
            snake.pop() # Remove the last segment to maintain length

    ax.clear()
    ax.set_xlim(-20, 20)
    ax.set_ylim(-20, 20)

    # Separate X and Y coordinates to plot the entire snake body
    snake_xs = [segment[0] for segment in snake]
    snake_ys = [segment[1] for segment in snake]
    ax.plot(snake_xs, snake_ys, 'ro-')   # 'ro-' draws red dots connected by a line
    ax.plot(apple_x, apple_y, 'go')      # Draw the green apple
    ax.set_title(f"Length: {len(snake)}")

    plt.pause(0.1)

plt.close()
