from textual.app import App, ComposeResult
from textual.widgets import Static
from textual.containers import Vertical, Horizontal, Grid
import random
from visualizer import render_bars
from algorithms.bubble import bubble_sort

class AlgorithmVisualizer(App):

    CSS_PATH = "styles.tcss"

    BINDINGS = [
        ("space", "toggle_play", "Play/Pause"),
        ("n", "step", "Step"),
        ("r", "reset", "Reset"),
        ("g", "generate", "Generate"),
        ("q", "quit", "Quit"),
    ]


#frontend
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


#functions
    def on_mount(self):

        self.query_one("#algorithms").border_title = "Algorithms"
        self.query_one("#configuration").border_title = "Configuration"
        self.query_one("#complexity").border_title = "Complexity"
        self.query_one("#visualizer").border_title = "Visualization"
        self.query_one("#stats").border_title = "Execution"

        self.original_array = [
            random.randint(1, 100)
            for _ in range(20)
        ]

        self.sort_timer = self.set_interval(
            0.1,
            self.tick,
            pause=True
        )

        self.reset_sort()



    def reset_sort(self):

        self.sort_timer.pause()

        self.array = self.original_array.copy()
        self.generator = bubble_sort(self.array)

        self.sort_running = False
        self.sort_complete = False

        self.comparisons = 0
        self.swaps = 0

        self.active_indices = () 
        self.sorted_indices = set()

        self.operation_type = "compare"
        self.operation_message = "Ready to sort."

        self.refresh_visualizer()



    def advance(self):

        if self.sort_complete:
            return

        try:
            step= next(self.generator)

        except StopIteration:

            self.sort_timer.pause()
            self.sort_running = False
            self.sort_complete = True

            self.active_indices = ()
            self.sorted_indices = set(range(len(self.array)))

            self.operation_message = "Sorting complete"

            self.refresh_visualizer()
            return

        self.operation_type = step["type"]
        self.active_indices = step["indices"]

        if self.operation_type == "compare":

            self.comparisons += 1

            i, j = self.active_indices

            self.operation_message = (
                f"Comparing {self.array[i]} and {self.array[j]}."
            )

        elif self.operation_type =="swap":

            self.swaps += 1

            i,j = self.active_indices

            self.operation_message = (
                f"Swapped elements at indices {i} and {j}"
            )

        elif self.operation_type == "sorted":

            self.sorted_indices.update(step["indices"])
            self.active_indices = ()

            self.operation_message = "Marked elements are sorted."

        self.refresh_visualizer()



    def refresh_visualizer(self):

        self.query_one("#chart", Static).update(
            render_bars(
                self.array,
                active=self.active_indices,
                sorted_indices=self.sorted_indices,
                operation= self.operation_type
            )
        )

        self.query_one("#stats", Static).update(
            f"{self.operation_message}\n"
            f"Comparisons: {self.comparisons}   "
            f"Swaps: {self.swaps}"
        )

        if self.sort_complete:
            status = "[#8dbf85]Complete[/]"

        elif self.sort_running:
            status = "[#8bceda]Running[/]"

        elif self.comparisons > 0:
            status = "[#e4b16d]Paused[/]"



    def tick(self):

        self.advance()



    def action_toggle_play(self):

        if self.sort_complete:
            return

        if self.sort_running:

            self.sort_timer.pause()
            self.sort_running = False

        else:

            self.sort_timer.resume()
            self.sort_running = True



    def action_step(self):

        self.advance()



    def action_reset(self):

        self.reset_sort()



    def action_generate(self):

        self.original_array = [
            random.randint(1, 100)
            for _ in range(20)
        ]

        self.reset_sort()



if __name__ == "__main__":
    AlgorithmVisualizer().run()
