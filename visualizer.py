from rich.text import Text


COLORS = {
    "unsorted": "#b0b3be",
    "compare": "#e4b16d",
    "swap": "#d47777",
    "write": "#d47777",
    "sorted": "#8dbf85"
}

 
def render_bars(
    array,
    height=15,
    active=(),
    sorted_indices=(),
    operation="compare"
):
 
    output = Text()
    maximum = max(array, default=1) or 1

    heights = [
        max(1, round(value / maximum * height))
        for value in array
    ]

    for row in range(height, 0, -1):

        for index, bar_height in enumerate(heights):

            if index in sorted_indices:
                color = COLORS["sorted"]

            elif index in active:
                color = COLORS[operation]

            else:
                color = COLORS["unsorted"]    

            if bar_height >= row: 
                output.append(
                    "██ ", style=color
                )
            else:
                output.append("   ")

        if row > 1:
            output.append("\n")

    return output 