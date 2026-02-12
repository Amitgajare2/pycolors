class PyColors:

    @staticmethod
    def colored(r, g, b, text, reset=True):
        out = f"\033[38;2;{r};{g};{b}m{text}"
        if reset:
            out += "\033[0m"
        return out

    @staticmethod
    def _grad_color(start_rgb, end_rgb, pos):
        r = int(start_rgb[0] + (end_rgb[0] - start_rgb[0]) * pos)
        g = int(start_rgb[1] + (end_rgb[1] - start_rgb[1]) * pos)
        b = int(start_rgb[2] + (end_rgb[2] - start_rgb[2]) * pos)
        return r, g, b

    @staticmethod
    def gradient(start_rgb, end_rgb, text, direction="right"):

        length = len(text)
        if length == 0:
            return ""

        reverse = direction.lower() in ["left", "bottom"]
        chars = text[::-1] if reverse else text

        result = ""

        for i, char in enumerate(chars):
            pos = i / max(length - 1, 1)
            r, g, b = PyColors._grad_color(start_rgb, end_rgb, pos)
            result += f"\033[38;2;{r};{g};{b}m{char}"

        return result + "\033[0m"

    @staticmethod
    def multi_gradient(text, colors):

        if len(colors) < 2:
            raise ValueError("Need at least 2 colors")

        result = ""
        length = len(text)

        for i, char in enumerate(text):
            pos = i / max(length - 1, 1)
            index = int(pos * (len(colors) - 1))
            r, g, b = colors[index]
            result += f"\033[38;2;{r};{g};{b}m{char}"

        return result + "\033[0m"

    @staticmethod
    def rainbow(text, palette):
        return PyColors.multi_gradient(text, palette)
