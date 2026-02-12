import sys
import time


def animate_text(text, palette, duration=3, speed=0.1):

    shift = 0
    start = time.time()

    while time.time() - start < duration:

        result = ""

        for i, char in enumerate(text):
            r, g, b = palette[(i + shift) % len(palette)]
            result += f"\033[38;2;{r};{g};{b}m{char}"

        sys.stdout.write("\r" + result + "\033[0m")
        sys.stdout.flush()

        shift += 1
        time.sleep(speed)

    print()

