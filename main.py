import time
from itertools import cycle



LENGHT = 55 #0, 54
HEIGHT = 11 #0, 10

def print_box(x, y):
    # TODO: Pesquisar sobre estes caracteres de escapte
    print("\033[H\033[J")
    top = build_edges()
    botton = build_edges()
    frame = build_frame(x, y)
    print(top)
    for line in frame:
        print(line)
    print(botton)

def build_edges():
    return LENGHT * "-"

def build_frame(x, y):
    lines = []

    for i in range(HEIGHT):
        line_content = "|" 

        for j in range(LENGHT - 2):
            if i == y and j == x:
                line_content += "."
            else:
                line_content += " "

        line_content += "|"
        lines.append(line_content)

    return lines


if __name__ == "__main__":
    print("Hello, World!")
    y, x = HEIGHT//2, LENGHT//2


    y_range = cycle([value for value in range(1, HEIGHT - 1)])
    x_range = cycle([value for value in range(1, LENGHT - 1)])

    HEIGHT = 11 #0, 10
    while True:
        x = x_range.__next__()
        print_box(x, y)
        time.sleep(0.1)