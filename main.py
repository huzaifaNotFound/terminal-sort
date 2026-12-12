from textual.app import App, ComposeResult
from textual.widgets import Static
from textual.containers import Vertical, Horizontal, Grid
import random

import time
from visualizer import render_bars

from algorithms.bubble import bubble_sort
from algorithms.selection import selection_sort
from algorithms.insertion import insertion_sort

class Chart(Static):

    def on_resize(self, event):

        if hasattr(self.app, "array"):
            self.app.refresh_visualizer()


class AlgorithmVisualizer(App):

    CSS_PATH = "styles.tcss"

    ALGORITHMS = {
        "bubble": {
            "name": "Bubble Sort",
            "function": bubble_sort,
            "best": "O(n)",
            "average": "O(n²)",
            "worst": "O(n²)",
            "space": "O(1)"
        },
        "selection": {
            "name" : "Selection Sort",
            "function":selection_sort,
            "best": "O(n²)",
            "average":"O(n²)",
            "worst":"O(n²)",
            "space": "O(1)"
        },
        "insertion": {
            "name": "Insertion Sort",
            "function": insertion_sort,
            "best": "O(n)",
            "average":"O(n²)",
            "worst":"O(n²)",
            "space":"O(1)"
        }
    }

    SPEEDS = [0.25, 0.5, 1, 2, 5, 10]

    BINDINGS = [
        ("space", "toggle_play", "Play/Pause"),
        ("n", "step", "Step"),
        ("r", "reset", "Reset"),
        ("g", "generate", "Generate"),
        ("q", "quit", "Quit"),
        ("1", "select_algorithm('bubble')", "Bubble Sort"),
        ("2", "select_algorithm('selection')", "Selection Sort"),
        ("3", "select_algorithm('insertion')", "Insertion Sort"),

        ("right", "increase_speed", "Faster"),
        ("left", "decrease_speed", "Slower"),

        ("a", "decrease_size", "Smaller Array"),
        ("d", "increase_size", "Larger Array"),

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

                yield Chart(
                    "Visualization goes here",
                    id="chart"
                )

                yield Static(
                    "[#b0b3be]■ Unsorted[/]   "
                    "[#e4b16d]■ Compare[/]   "
                    "[#d47777]■ Swap[/]   "
                    "[#8dbf85]■ Sorted[/]",
                    id="legend"
                )

                yield Static(
                    "Ready to sort.\n"
                    "Comparisons: 0   Swaps: 0",
                    id="stats"
                )

                yield Static(
                    "Space Play/Pause | N Step | R Reset | G Generate | "
                    "1-3 Algorithm | ←/→ Speed | A/D Size | Q Quit",
                    id="shortcuts",
                    markup=False
                )

#functions
    def on_mount(self):

        self.query_one("#algorithms").border_title = "Algorithms"
        self.query_one("#configuration").border_title = "Configuration"
        self.query_one("#complexity").border_title = "Complexity"
        self.query_one("#visualizer").border_title = "Visualization"
        self.query_one("#stats").border_title = "Execution"

        self.selected_algorithm = "bubble"

        self.array_size = 20

        self.speed_index = 2
        self.speed = self.SPEEDS[self.speed_index]

        self.original_array = [
            random.randint(1,100)
            for _ in range(self.array_size)
        ]

        self.sort_timer = self.set_interval(
            0.1 / self.speed,
            self.tick,
            pause=True
        )

        self.reset_sort()
        self.refresh_sidebar()
        self.call_after_refresh(
        self.refresh_visualizer
        )



    def reset_sort(self):

        self.sort_timer.pause()

        self.array = self.original_array.copy()
        algorithm = self.ALGORITHMS[self.selected_algorithm]["function"]

        self.generator = algorithm(self.array)

        self.sort_running = False
        self.sort_complete = False

        self.comparisons = 0
        self.swaps = 0
        self.steps = 0

        self.elapsed_time = 0.0
        self.started_at = None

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

            self.pause_playback()
            self.sort_complete = True

            self.active_indices = ()
            self.sorted_indices = set(range(len(self.array)))

            self.operation_message = "Sorting complete"

            self.refresh_visualizer()
            return

        self.steps += 1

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

    def action_select_algorithm(self, algorithm):
        if algorithm == self.selected_algorithm:
            return

        self.selected_algorithm = algorithm

        self.reset_sort()
        self.refresh_sidebar()

    def update_speed(self):
        self.speed = self.SPEEDS[self.speed_index]

        self.sort_timer.stop()

        self.sort_timer = self.set_interval(
            0.1 / self.speed,
            self.tick,
            pause= not self.sort_running
        )

        self.refresh_sidebar()

#speeds
    def action_increase_speed(self):

        if self.speed_index < len(self.SPEEDS) - 1:

            self.speed_index += 1
            self.update_speed()


    def action_decrease_speed(self):

        if self.speed_index > 0:
            self.speed_index -=1
            self.update_speed()

    def render_progress(self):

        total = len(self.array)

        if total == 0:
            return "Sorted: 0%"

        progress = len(self.sorted_indices) / total

        percentage = int(progress * 100)

        width = 20

        filled = int(progress * width)

        bar = "█" * filled
        empty = "░" * (width - filled)

        return (
            f"Sorted: "
            f"[#8dbf85]{bar}[/]"
            f"[#414350]{empty}[/] "
            f"{percentage}%"
        )

    def draw_chart(self):

        chart = self.query_one("#chart", Static)

        width = chart.content_size.width
        height = int(chart.content_size.height * 0.7)

        if width <= 0 or height <= 0:
            return

        chart.update(
            render_bars(
                self.array,
                height=height,
                width=width,
                active=self.active_indices,
                sorted_indices=self.sorted_indices,
                operation=self.operation_type
            ),
            layout=False
        )


    def refresh_visualizer(self):

        self.draw_chart()

        self.query_one("#stats", Static).update(
            f"{self.operation_message}\n"
            f"Comparisons: {self.comparisons}   "
            f"Swaps: {self.swaps}   "
            f"Steps: {self.steps}   "
            f"Time: {self.get_elapsed_time():.2f}s\n"
            f"{self.render_progress()}"
        )

        if self.sort_complete:
            status = "[#8dbf85]Complete[/]"

        elif self.sort_running:
            status = "[#8bceda]Running[/]"

        elif self.steps > 0:
            status = "[#e4b16d]Paused[/]"

        else:
            status = "[#b0b3be]Ready[/]"

        algorithm_name = self.ALGORITHMS[
            self.selected_algorithm
        ]["name"]

        self.query_one("#algorithm", Static).update(
            f"{algorithm_name} | {status}"
        )


#sidebar
    
    def refresh_sidebar(self):

        algorithm_text = []
        for index, (key, info ) in enumerate(
            self.ALGORITHMS.items(), start=1
        ):

            if key == self.selected_algorithm:
                algorithm_text.append(
                    f"[#e4b16d]> {index}. {info['name']}[/]"
                )

            else:
                algorithm_text.append(
                    f"[#b0b3be]  {index}. {info['name']}[/]"
                )
        self.query_one("#algorithms", Static).update(
            "\n".join(algorithm_text)
        )


        self.query_one("#configuration", Static).update(
            f"Size: {self.array_size}\n"
            f"Speed: {self.speed:g}x\n"
            f"Data: Random"
        )
        info = self.ALGORITHMS[self.selected_algorithm]

        self.query_one("#complexity", Static).update(
            f"Best: {info['best']}\n"
            f"Average: {info['average']}\n"
            f"Worst: {info['worst']}\n"
            f"Space: {info['space']}"
        )


    def tick(self):

        self.advance()

    def get_elapsed_time(self):

        elapsed = self.elapsed_time

        if self.started_at is not None:

            elapsed += time.monotonic() - self.started_at

        return elapsed

    def pause_playback(self):

        if self.started_at is not None:

            self.elapsed_time += (
                time.monotonic() - self.started_at
            )

            self.started_at = None

        self.sort_running = False

        self.sort_timer.pause()

    def action_toggle_play(self):

        if self.sort_complete:
            self.reset_sort()

        if self.sort_running:

            self.pause_playback()

        else:

            self.sort_running = True
            self.started_at = time.monotonic()

            self.sort_timer.resume()

        self.refresh_visualizer()



    def action_step(self):

        self.pause_playback()
        self.advance()



    def action_reset(self):

        self.reset_sort()


#arrays
    def action_generate(self):

        self.original_array = [
            random.randint(1, 100)
            for _ in range(self.array_size)
        ]

        self.reset_sort()

    def action_increase_size(self):

        if self.array_size < 40:
            self.array_size +=5
            self.action_generate()
            self.refresh_sidebar()

    def action_decrease_size(self):
        if self.array_size > 5:
            self.array_size -= 5

            self.action_generate()
            self.refresh_sidebar()



if __name__ == "__main__":
    AlgorithmVisualizer().run()
