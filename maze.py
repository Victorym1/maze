import random
import os
from PIL import Image, ImageDraw, ImageFont

def generate_maze(width=21, height=21):
    if width % 2 == 0 or height % 2 == 0:
        raise ValueError("Ширина и высота должны быть нечётными")
    
    # Инициализация
    maze = [['#' for _ in range(width)] for _ in range(height)]
    start_x, start_y = 1, 1
    maze[start_y][start_x] = ' '
    
    frontiers = [(start_x, start_y)]
    cells = [(start_x, start_y)]
    
    while frontiers:
        x, y = random.choice(frontiers)
        frontiers.remove((x, y))
        
        # Случайный сосед
        neighbors = [(x+dx, y+dy) for dx, dy in [(0,2),(0,-2),(2,0),(-2,0)]
                    if 0 < x+dx < width-1 and 0 < y+dy < height-1 and maze[y+dy][x+dx] == '#']
        if neighbors:
            nx, ny = random.choice(neighbors)
            maze[y + (ny-y)//2][x + (nx-x)//2] = ' '
            maze[ny][nx] = ' '
            cells.append((nx, ny))
            frontiers.append((nx, ny))
            for dx, dy in [(0,2),(0,-2),(2,0),(-2,0)]:
                fx, fy = nx+dx, ny+dy
                if 0 < fx < width-1 and 0 < fy < height-1 and maze[fy][fx] == '#' and (fx, fy) not in frontiers:
                    frontiers.append((fx, fy))
    
    # Вход и выход
    maze[0][1] = 'S'
    maze[height-1][width-2] = 'E'
    return maze

def print_maze(maze):
    return "\n".join("".join(row) for row in maze)

def save_maze_png(maze, filename="maze.png", cell_size=20):
    width, height = len(maze[0]), len(maze)
    img = Image.new('RGB', (width * cell_size, height * cell_size), 'black')
    draw = ImageDraw.Draw(img)
    font = ImageFont.load_default()
    
    for y in range(height):
        for x in range(width):
            color = 'white' if maze[y][x] == ' ' else 'black'
            if maze[y][x] == 'S': color = 'green'
            if maze[y][x] == 'E': color = 'red'
            draw.rectangle([x*cell_size, y*cell_size, (x+1)*cell_size, (y+1)*cell_size], fill=color)
            if maze[y][x] in 'SE':
                draw.text((x*cell_size + 5, y*cell_size + 5), maze[y][x], fill='white', font=font)
    
    img.save(filename)
    print(f"Лабиринт сохранён: {filename}")

def main():
    print("Генератор лабиринтов (алгоритм Прима)")
    try:
        w = int(input("Ширина (нечётная, ≥9): ") or "21")
        h = int(input("Высота (нечётная, ≥9): ") or "21")
        if w < 9 or h < 9 or w % 2 == 0 or h % 2 == 0:
            print("Используются значения по умолчанию: 21x21")
            w, h = 21, 21
    except:
        w, h = 21, 21
    
    maze = generate_maze(w, h)
    print("\n" + print_maze(maze))
    
    choice = input("\nСохранить как PNG? (y/n): ").strip().lower()
    if choice == 'y':
        filename = input("Имя файла (по умолчанию maze.png): ").strip() or "maze.png"
        save_maze_png(maze, filename)

if __name__ == "__main__":
    main()
