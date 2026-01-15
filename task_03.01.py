DIRECTIONS = ["Up", "Down", "Left", "Right"]
CELL_SIZE = 10

coord = lambda: tuple([int(i) for i in input().split()])
head = coord()
body1 = coord()
body2 = coord()
snake = [head, body1, body2]
direction = input()
# print(snake)


def move_snake():
    head_x, head_y = snake[0]

    # Определяем новое положение головы
    if direction == "Up":
        new_head = (head_x, head_y - CELL_SIZE)
    elif direction == "Down":
        new_head = (head_x, head_y + CELL_SIZE)
    elif direction == "Left":
        new_head = (head_x - CELL_SIZE, head_y)
    elif direction == "Right":
        new_head = (head_x + CELL_SIZE, head_y)
    else:
        new_head = (0, 0)

    # Добавляем голову в начало списка
    snake.insert(0, new_head)

    snake.pop()


move_snake()
[print(f'{item[0]} {item[1]}') for item in snake]
