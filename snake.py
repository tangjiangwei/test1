import curses
import random
import time

def main(stdscr):
    curses.curs_set(0)
    stdscr.nodelay(True)
    stdscr.timeout(100)

    sh, sw = stdscr.getmaxyx()
    h, w = min(24, sh - 2), min(60, sw - 2)
    start_y, start_x = (sh - h) // 2, (sw - w) // 2

    win = curses.newwin(h, w, start_y, start_x)
    win.keypad(True)
    win.border()

    snake = [(h // 2, w // 4 + i) for i in range(3, 0, -1)]
    direction = curses.KEY_RIGHT
    score = 0

    def place_food():
        while True:
            y = random.randint(1, h - 2)
            x = random.randint(1, w - 2)
            if (y, x) not in snake:
                return (y, x)

    food = place_food()

    def draw():
        win.clear()
        win.border()
        win.addstr(0, 2, f" 贪吃蛇 | 分数: {score} | WASD/方向键移动 | Q退出 ")
        win.addch(food[0], food[1], '*', curses.A_BOLD)
        for i, (y, x) in enumerate(snake):
            ch = '@' if i == 0 else 'o'
            win.addch(y, x, ch)
        win.refresh()

    while True:
        draw()

        key = win.getch()
        if key == ord('q') or key == ord('Q'):
            break

        dirs = {
            curses.KEY_UP: curses.KEY_UP, ord('w'): curses.KEY_UP, ord('W'): curses.KEY_UP,
            curses.KEY_DOWN: curses.KEY_DOWN, ord('s'): curses.KEY_DOWN, ord('S'): curses.KEY_DOWN,
            curses.KEY_LEFT: curses.KEY_LEFT, ord('a'): curses.KEY_LEFT, ord('A'): curses.KEY_LEFT,
            curses.KEY_RIGHT: curses.KEY_RIGHT, ord('d'): curses.KEY_RIGHT, ord('D'): curses.KEY_RIGHT,
        }
        opposites = {
            curses.KEY_UP: curses.KEY_DOWN,
            curses.KEY_DOWN: curses.KEY_UP,
            curses.KEY_LEFT: curses.KEY_RIGHT,
            curses.KEY_RIGHT: curses.KEY_LEFT,
        }
        if key in dirs and dirs[key] != opposites.get(direction):
            direction = dirs[key]

        head = snake[0]
        if direction == curses.KEY_UP:
            new_head = (head[0] - 1, head[1])
        elif direction == curses.KEY_DOWN:
            new_head = (head[0] + 1, head[1])
        elif direction == curses.KEY_LEFT:
            new_head = (head[0], head[1] - 1)
        else:
            new_head = (head[0], head[1] + 1)

        # 碰墙或撞自身
        if (new_head[0] <= 0 or new_head[0] >= h - 1 or
                new_head[1] <= 0 or new_head[1] >= w - 1 or
                new_head in snake):
            win.addstr(h // 2, w // 2 - 5, " 游戏结束! ")
            win.addstr(h // 2 + 1, w // 2 - 7, f" 最终得分: {score} ")
            win.refresh()
            time.sleep(2)
            break

        snake.insert(0, new_head)
        if new_head == food:
            score += 10
            food = place_food()
        else:
            snake.pop()

curses.wrapper(main)
