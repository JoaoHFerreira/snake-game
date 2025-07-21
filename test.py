import sys
import termios
import tty
import time
import select

def main():
    fd = sys.stdin.fileno()
    old_settings = termios.tcgetattr(fd)
    
    
    tty.setraw(sys.stdin.fileno())
    while True:
        if select.select([sys.stdin], [], [], 0.1) == ([sys.stdin], [], []):
            char = sys.stdin.read(1)
            if ord(char) == 3:
                break
            if char == 'd':
                print(f"\r\nleft")
            elif char == 'a':
                print(f"\r\nright")
            elif char == 's':
                print(f"\r\nup")
            elif char == 'w':
                print(f"\r\ndown")
        else:
            print(f"\r\nnothing")
        
        time.sleep(0.5)
            
    

if __name__ == "__main__":
    main()