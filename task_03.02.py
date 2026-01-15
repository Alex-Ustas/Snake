DIRECTIONS = ["Up", "Down", "Left", "Right"]
CELL_SIZE = 10

coord = lambda: tuple([int(i) for i in input().split()])
head = coord()
body1 = coord()
body2 = coord()
food = coord()
snake = [head, body1, body2]
direction = input()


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

    # Удаляем хвост, если не съедена еда
    if new_head == food:
        print('Омномном')
    else:
        print(':|')
        snake.pop()


move_snake()
