import tkinter as tk
from PIL import Image, ImageTk, ImageOps

import flagnmonster as fnm
from direction import Direction

def create_grid():
    global grid, character_label
    grid = []
    for i in range(grid_size):
        row = []
        for j in range(grid_size):
            frame = tk.Frame(main_frame, bg="black", width=cell_size, height=cell_size, borderwidth=0)
            frame.grid(row=i, column=j)
            frame.grid_propagate(False)
            row.append(frame)
        grid.append(row)

    character_label = tk.Label(grid[3][3], image=img_mc_up, bg="white", bd=0)
    character_label.pack(fill="both", expand=True, padx=0, pady=0)

def reset_grid():
    if grid == None:
        create_grid()
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            grid[i][j].configure(bg="black")
            if i != grid_size//2 or j != grid_size//2:
                for child in grid[i][j].winfo_children():
                    child.destroy()

def update_grid():
    global character_label
    reset_grid()

    # left and right cells
    grid[3][3].configure(bg="white")
    if direction == 0:
        character_label.configure(image=img_mc_up)
        left = grid[3][2]
        right = grid[3][4]
    elif direction == 1:
        character_label.configure(image=img_mc_right)
        left = grid[2][3]
        right = grid[4][3]
    elif direction == 2:
        character_label.configure(image=img_mc_down)
        left = grid[3][4]
        right = grid[3][2]
    elif direction == 3:
        character_label.configure(image=img_mc_left)
        left = grid[4][3]
        right = grid[2][3]
    left.configure(bg="gray") if game_info["l"] else left.configure(bg="white")
    if game_info["flag"] == -1 and game_info["monster"] == -1:
        img_monster_flag = img_monster_flag_right if direction < 2 else img_monster_flag_left
        monster_flag_label = tk.Label(left, image=img_monster_flag, bg="white", bd=0)
        monster_flag_label.pack(fill="both", expand=True, padx=0, pady=0)
    else:
        if game_info["flag"] == -1:
            flag_label = tk.Label(left, image=img_flag, bg="white", bd=0)
            flag_label.pack(fill="both", expand=True, padx=0, pady=0)
        if game_info["monster"] == -1:
            img_monster = img_monster_right if direction < 2 else img_monster_left
            monster_label = tk.Label(left, image=img_monster, bg="white", bd=0)
            monster_label.pack(fill="both", expand=True, padx=0, pady=0)
    right.configure(bg="gray") if game_info["r"] else right.configure(bg="white")
    if game_info["flag"] == -2 and game_info["monster"] == -2:
        img_monster_flag = img_monster_flag_right if direction > 1 else img_monster_flag_left
        monster_flag_label = tk.Label(right, image=img_monster_flag, bg="white", bd=0)
        monster_flag_label.pack(fill="both", expand=True, padx=0, pady=0)
    else:
        if game_info["flag"] == -2:
            flag_label = tk.Label(right, image=img_flag, bg="white", bd=0)
            flag_label.pack(fill="both", expand=True, padx=0, pady=0)
        if game_info["monster"] == -2:
            img_monster = img_monster_right if direction > 1 else img_monster_left
            monster_label = tk.Label(right, image=img_monster, bg="white", bd=0)
            monster_label.pack(fill="both", expand=True, padx=0, pady=0)

    # up cells
    for i in range(1, game_info["d"]+2):
        x, y = 3, 3
        c = i if direction < 2 else -i
        if direction % 2 == 0:
            y -= c
        else:
            x += c
        if i != game_info["d"]+1:
            up = grid[y][x]
            up.configure(bg="white")
        elif not x in [-1, grid_size] and not y in [-1, grid_size]:
            up = grid[y][x]
            up.configure(bg="gray")

        # monster and flag
        if i == game_info["flag"] and i == game_info["monster"]:
            img_monster_flag = img_monster_flag_right if direction in [0, 3] else img_monster_flag_left
            monster_flag_label = tk.Label(grid[y][x], image=img_monster_flag, bg="white", bd=0)
            monster_flag_label.pack(fill="both", expand=True, padx=0, pady=0)
        else:
            if i == game_info["flag"]:
                flag_label = tk.Label(grid[y][x], image=img_flag, bg="white", bd=0)
                flag_label.pack(fill="both", expand=True, padx=0, pady=0)
            if i == game_info["monster"]:
                img_monster = img_monster_right if direction in [0, 3] else img_monster_left
                monster_label = tk.Label(grid[y][x], image=img_monster, bg="white", bd=0)
                monster_label.pack(fill="both", expand=True, padx=0, pady=0)

def show_death_screen():
    global main_frame, grid
    main_frame.configure(bg="red")
    grid = None
    for child in main_frame.winfo_children():
        child.destroy()

    death_label = tk.Label(main_frame, text="💀 You Died! 💀", font=("TkDefaultFont", 40), fg="black", bg="red")
    death_label.pack(expand=True, fill="both")
    bottom_label = tk.Label(main_frame, text="Press R to restart", font=("TkDefaultFont", 16), fg="black", bg="red")
    bottom_label.pack(side="bottom", pady=(0, 20))

def show_victory_screen():
    global main_frame, grid
    main_frame.configure(bg="#003f5c")
    grid = None
    for child in main_frame.winfo_children():
        child.destroy()

    victory_label = tk.Label(main_frame, text="🎉 You Win! 🎉", font=("TkDefaultFont", 40), fg="white", bg="#003f5c")
    victory_label.pack(expand=True, fill="both")
    bottom_label = tk.Label(main_frame, text="Press R to restart", font=("TkDefaultFont", 16), fg="white", bg="#003f5c")
    bottom_label.pack(side="bottom", pady=(0, 20))

def move(movement):
    global flagnmonster, game_info
    if game_info in (-1, 1): # game over
        return
    game_info = flagnmonster.move(movement)
    if game_info in (-1, 1): # game over
        show_victory_screen() if game_info == 1 else show_death_screen()
        return
    update_grid()

def move_agent(position, dir):
    global direction, game_info
    game_info = position
    if game_info in (-1, 1): # game over
        show_victory_screen() if game_info == 1 else show_death_screen()
        return
    direction = Direction(dir)
    root.after(0, update_grid)

root = tk.Tk()

cell_size = 70
grid_size = 7
window_width = grid_size * cell_size
window_height = grid_size * cell_size
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()
x = (screen_width // 2) - (window_width // 2)
y = (screen_height // 2) - (window_height // 2) - (screen_height // 10)
root.geometry(f"{window_width}x{window_height}+{x}+{y}")
root.resizable(False, False)

main_frame = tk.Frame(root, bg="black", borderwidth=0)
main_frame.pack()

img_mc_up = Image.open("assets/main_character_up.png")
img_mc_up = img_mc_up.resize((cell_size, cell_size), Image.NEAREST)
img_mc_up = ImageTk.PhotoImage(img_mc_up)
img_mc_down = Image.open("assets/main_character_down.png")
img_mc_down = img_mc_down.resize((cell_size, cell_size), Image.NEAREST)
img_mc_down = ImageTk.PhotoImage(img_mc_down)
img_mc_right = Image.open("assets/main_character_right.png")
img_mc_right = img_mc_right.resize((cell_size, cell_size), Image.NEAREST)
img_mc_right = ImageTk.PhotoImage(img_mc_right)
img_mc_left = ImageOps.mirror(Image.open("assets/main_character_right.png"))
img_mc_left = img_mc_left.resize((cell_size, cell_size), Image.NEAREST)
img_mc_left = ImageTk.PhotoImage(img_mc_left)

img_flag = Image.open("assets/flag.png")
img_flag = img_flag.resize((cell_size, cell_size), Image.NEAREST)
img_monster_right = Image.open("assets/monster.png")
img_monster_right = img_monster_right.resize((cell_size, cell_size), Image.NEAREST)
img_monster_left = ImageOps.mirror(Image.open("assets/monster.png"))
img_monster_left = img_monster_left.resize((cell_size, cell_size), Image.NEAREST)
img_monster_flag_right = Image.alpha_composite(img_monster_right.convert("RGBA"), img_flag.convert("RGBA"))
img_monster_flag_left = Image.alpha_composite(img_monster_left.convert("RGBA"), img_flag.convert("RGBA"))

img_flag = ImageTk.PhotoImage(img_flag)
img_monster_right = ImageTk.PhotoImage(img_monster_right)
img_monster_left = ImageTk.PhotoImage(img_monster_left)
img_monster_flag_right = ImageTk.PhotoImage(img_monster_flag_right)
img_monster_flag_left = ImageTk.PhotoImage(img_monster_flag_left)

grid = None
character_label = None
create_grid()
main_frame.pack_propagate(False)

flagnmonster = None
direction = None
game_info = None

def on_key(event):
    global direction, game_info

    char = event.keysym.lower()

    if char == "w" or char == "up":
        movement = 0
    elif char == "a" or char == "left":
        movement = 1
        direction.turn_left()
    elif char == "d" or char == "right":
        movement = 2
        direction.turn_right()
    elif char == "r":
        flagnmonster.start_game()
        direction = Direction(flagnmonster.player_direction)
        game_info = flagnmonster.get_game_info()
        update_grid()
        return
    else:
        movement = None

    move(movement)

def bind_keys():
    root.bind("<Key>", on_key)

def start(flagnmonster_module: fnm):
    global flagnmonster, direction, game_info
    flagnmonster = flagnmonster_module
    direction = Direction(flagnmonster.player_direction)
    game_info = flagnmonster.get_game_info()
    update_grid()
    root.mainloop()
