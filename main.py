import time
from custom_cycle import cycle, previous
import sys
import select
import termios
import tty



LENGTH = 55
HEIGHT = 11

def get_char_if_available(char):
    time.sleep(0.05)
    if sys.stdin in select.select([sys.stdin], [], [], 0)[0]:
        return sys.stdin.read(1)     
    return char

def print_box(x, y, char='.'):
    sys.stdout.write("\033[H\033[J")
    sys.stdout.flush()
    
    top = build_edges()
    bottom = build_edges()
    frame = build_frame(x, y, char)
    
    output = top + "\n"
    for line in frame:
        output += line + "\n"
    output += bottom
    
    sys.stdout.write(output)
    sys.stdout.flush()

def build_edges():
    return LENGTH * "-"

def build_frame(x, y, char):
    lines = []
    for i in range(HEIGHT):
        line_content = "|"
        for j in range(LENGTH - 2):
            if i == y and j == x:
                line_content += char
            else:
                line_content += " "
        line_content += "|"
        lines.append(line_content)
    return lines

def setup_terminal():
    old_settings = termios.tcgetattr(sys.stdin)
    tty.setcbreak(sys.stdin.fileno())  # Use cbreak instead of raw
    return old_settings

if __name__ == "__main__":
    setup_terminal()
    
    y, x = HEIGHT // 2, LENGTH // 2
    y_range = cycle([value for value in range(1, HEIGHT - 1)])
    x_range = cycle([value for value in range(1, LENGTH - 1)])
    char = "."

    
    while True:
        char = get_char_if_available(char)

        match char:
            case "d":
                x = next(x_range)
            case "a":
                x = previous(x_range)
            case "w":
                y = previous(y_range)
            case "s":
                y = next(y_range)
            case _:
                pass
            
        print_box(x, y, char)
        
    