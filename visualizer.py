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
    operation="compare",
    width=60
):

    output = Text()

    n = len(array)

    if n == 0 or height <= 0 or width <= 0:
        return output

    if width < n:
        return Text(
            "Terminal too narrow.",
            style="#e4b16d"
        )

    gap = 1 if width >= 2 * n - 1 else 0

    bar_width = max(1, int(((width + gap) // n - gap) * 0.8))

    maximum = max(array) or 1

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
                    "█" * bar_width,
                    style=color
                )

            else:

                output.append(" " * bar_width)

            if index < n - 1:
                output.append(" " * gap)

        if row > 1:
            output.append("\n")

    return output