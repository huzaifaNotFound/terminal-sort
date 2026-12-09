from rich.text import Text


def render_bars(array, height=15):
 
    output = Text()
    maximum = max(array, default=1) or 1

    heights = [
        max(1, round(value / maximum * height))
        for value in array
    ]

    for row in range(height, 0, -1):

        for bar_height in heights: 

            if bar_height >= row: 
                output.append(
                    "██", style="#b0b3be"
                )
            else:
                output.append("   ")

        if row > 1:
            output.append("\n")

    return output 