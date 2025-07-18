import time


def build_edges():
    return 55 * "-"

def build_frame():
    lines = []
    for i in range(11):
        line_content = "|" + 53 * " " + "|"
        lines.append(line_content)

    return lines

def print_box(frame):
    print("\033[H\033[J")
    top = build_edges()
    botton = build_edges()
    frame = build_frame()
    print(top)
    for line in frame:
        print(line)
    print(botton)


if __name__ == "__main__":
    print("Hello, World!")
    value = 0
    while True:
        print_box(value)
        time.sleep(1)
        value += 1