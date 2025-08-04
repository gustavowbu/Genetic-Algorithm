import random
from direction import Direction

def create_grid():
    global grid

    # initializing grid
    grid = []
    for i in range(grid_size[0]):
        row = []
        for j in range(grid_size[1]):
            row.append(0)
        grid.append(row)

    # walking ant algorithm
    last_direction = Direction(3)
    steps = (grid_size[1] * grid_size[0]) // 5
    ant = (grid_size[0]//2, grid_size[1]//2)
    walking_ant(ant, steps, last_direction)
    last_direction = Direction(1)
    ant = (ant[0], ant[1]-1)
    walking_ant(ant, steps, last_direction)

    return grid

def walking_ant(ant, steps, last_direction):
    global grid

    for step in range(steps):
        grid[ant[0]][ant[1]] = 1

        while True:
            direction = Direction(random.randint(0, 3))
            if direction == last_direction:
                continue

            new_y, new_x = direction.move(ant)

            if valid_y(new_y) and valid_x(new_x):
                break

        last_direction = direction + (2 * player_direction.sign())
        ant = (new_y, new_x)

def valid_x(x):
    if x > -1 and x < grid_size[1]:
        return True
    return False
def valid_y(y):
    if y > -1 and y < grid_size[0]:
        return True
    return False

def get_random_tile(exceptions = []):
    while True:
        x = random.randint(0, grid_size[1]-1)
        y = random.randint(0, grid_size[0]-1)
        tile = (y, x)

        if tile in exceptions:
            continue

        if grid[y][x]:
            break
    return tile

def move_monster():
    # initial direction based on player location
    y_dif = player[0] - monster[0]
    x_dif = player[1] - monster[1]
    if abs(x_dif) < abs(y_dif):
        direction = 2 if y_dif > 0 else 0
    else:
        direction = 1 if x_dif > 0 else 3
    direction = Direction(direction)

    for i in range(4):
        # if that direction doesn't work, try right
        if i == 1:
            direction.turn_right()
        # if that direction doesn't work, try left
        elif i == 2:
            direction.turn_left(times=2)
        # if that direction doesn't work, try backwards
        elif i == 3:
            direction.turn_left()

        new_y, new_x = direction.move(monster)
        if valid_y(new_y) and valid_x(new_x) and grid[new_y][new_x]:
            return (new_y, new_x)

def check_game_over():
    global game_over
    if monster == player: # death
        game_over = True
        return -1
    if flag == player: # victory
        game_over = True
        return 1
    return 0

def get_game_info():
    game_over_info = check_game_over()
    if game_over_info != 0:
        return game_over_info

    # flag, monster
    flag_info = 0
    monster_info = 0

    # l
    player_direction.turn_left()
    l_y, l_x = player_direction.move(player)
    if monster == (l_y, l_x):
        monster_info = -1
    if flag == (l_y, l_x):
        flag_info = -1
    l = True if not (valid_y(l_y) and valid_x(l_x)) else bool(1 - grid[l_y][l_x])
    # r
    player_direction.turn_right(2)
    r_y, r_x = player_direction.move(player)
    if monster == (r_y, r_x):
        monster_info = -2
    if flag == (r_y, r_x):
        flag_info = -2
    r = True if not (valid_y(r_y) and valid_x(r_x)) else bool(1 - grid[r_y][r_x])
    player_direction.turn_left()

    # d
    d = 0
    max_d = 3
    new_y, new_x = player
    new_pos = (new_y, new_x)
    for i in range(max_d):
        new_y, new_x = player_direction.move(new_pos)
        new_pos = (new_y, new_x)
        if not valid_y(new_y) or not valid_x(new_x) or not grid[new_y][new_x]:
            break
        d += 1
        if flag == new_pos:
            flag_info = d
        if monster == new_pos:
            monster_info = d

    return {"l": l, "r": r, "d": d, "flag": flag_info, "monster": monster_info}

c = None
grid_size = (5, 6)

grid = None
player = None
flag = None
monster = None

game_over = None
turn = None
player_direction = Direction(0)

def start_game():
    global grid, player, flag, monster, game_over, turn, player_direction

    grid = create_grid()
    player = get_random_tile()
    flag = get_random_tile(exceptions=[player])
    monster = get_random_tile(exceptions=[player])

    game_over = False
    turn = 0
    player_direction = Direction(random.randint(0, 3))

def move(movement: int):
    global player, turn, monster

    if movement == 0: # walk forward
        new_y, new_x = player_direction.move(player)
        if valid_y(new_y) and valid_x(new_x) and grid[new_y][new_x]:
            player = (new_y, new_x)

        turn += 1
        if turn % 2 == 0:
            monster = move_monster()
    elif movement == 1: # turn left
        player_direction.turn_left()
    elif movement == 2: # turn right
        player_direction.turn_right()

    game_info = get_game_info()
    return game_info
