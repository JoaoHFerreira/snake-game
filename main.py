import time


LENGHT = 55
HEIGHT = 11

def print_box(x, y):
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
    x, y = LENGHT//2, HEIGHT//2
    while True:
        print_box(x, y)
        time.sleep(1)