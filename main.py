from textual.app import App, ComposeResult
from textual.widgets import Static

class AlgorithmVisualizer(App):

    CSS_PATH = "styles.tcss"

    def compose(self) -> ComposeResult:

        yield Static(
        "Algorithm Visualizer",
        id="heading"
    )

        yield Static(
            "Bubble Sort",
            id="algorithm"
     )

        yield Static(
            "Comparisons: 0",
            classes="muted"
     )

        yield Static(
            "Swaps: 0",
            classes="muted"
     )


if __name__ == "__main__":
    AlgorithmVisualizer().run()