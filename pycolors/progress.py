import sys


def _grad_color(start_rgb, end_rgb, pos):
    r = int(start_rgb[0] + (end_rgb[0] - start_rgb[0]) * pos)
    g = int(start_rgb[1] + (end_rgb[1] - start_rgb[1]) * pos)
    b = int(start_rgb[2] + (end_rgb[2] - start_rgb[2]) * pos)
    return r, g, b


def progress_bar(progress, total=100, width=40,
                 start_rgb=(0,255,0),
                 end_rgb=(0,100,255),
                 show_percent=True):

    progress = max(0, min(progress, total))
    ratio = progress / total
    filled = int(width * ratio)

    bar = ""

    for i in range(width):

        pos = i / max(width - 1, 1)
        r, g, b = _grad_color(start_rgb, end_rgb, pos)

        if i < filled:
            bar += f"\033[38;2;{r};{g};{b}m█"
        else:
            bar += "\033[38;2;80;80;80m░"

    percent_text = f" {int(ratio*100)}%" if show_percent else ""

    sys.stdout.write("\r" + bar + "\033[0m" + percent_text)
    sys.stdout.flush()

    if progress >= total:
        print()


