from textual.app import App, ComposeResult
from textual.widgets import Static
from textual.containers import Vertical, Horizontal, Grid
import random
from visualizer import render_bars

class AlgorithmVisualizer(App):

    CSS_PATH = "styles.tcss"

    def compose(self) -> ComposeResult:

        yield Static(
            "Algorithm Visualizer",
            id="topbar"
        )

        with Horizontal(id="workspace"):

            with Vertical(id="sidebar"):

                yield Static(
                    "> Bubble Sort\n"
                    "  Selection Sort\n"
                    "  Insertion Sort",
                    id="algorithms"
                )

                yield Static(
                    "Size: 20\n"
                    "Speed: 1x\n"
                    "Data: Random",
                    id="configuration"
                )

                yield Static(
                    "Time: O(n²)\n"
                    "Space: O(1)",
                    id="complexity"
                )

            with Vertical(id="visualizer"):

                yield Static(
                    "Bubble Sort",
                    id="algorithm"
                )

                yield Static(
                    "Visualization goes here",
                    id="chart"
                )

                yield Static(
                    "Ready to sort.\n"
                    "Comparisons: 0   Swaps: 0",
                    id="stats"
                )

                yield Static(
                    "space Play/Pause  n Step  r Reset  g Generate  q Quit",
                    id="shortcuts"
                )

    def on_mount(self):

        self.query_one("#algorithms").border_title = "Algorithms"

        self.query_one("#configuration").border_title = "Configuration"

        self.query_one("#complexity").border_title = "Complexity"

        self.query_one("#visualizer").border_title = "Visualization"

        self.query_one("#stats").border_title = "Execution"

        self.array = [
            random.randint(1,100)
            for _ in range(20)
        ]

        self.query_one("#chart", Static).update(
            render_bars(
                 self.array,
                 active=(),
                 sorted_indices=(),
                 operation="compare"
    )
)


if __name__ == "__main__":
    AlgorithmVisualizer().run()
