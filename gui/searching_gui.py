
import customtkinter as ctk
import subprocess
import os

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from results_manager import results_manager

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class SearchingAnalyzer(ctk.CTkToplevel):

    def __init__(self, parent):
        super().__init__(parent)

        self.title("IndicFind | Searching Analyzer")
        self.geometry("1100x950")
        self.configure(fg_color="#10131C")

        self.base_path = os.path.dirname(
            os.path.dirname(os.path.abspath(__file__))
        )

        self.search_path = os.path.join(
            self.base_path, "searching"
        )

        self.create_interface()

    def create_interface(self):

        title = ctk.CTkLabel(
            self,
            text="SEARCHING ANALYZER",
            font=("Arial", 30, "bold")
        )
        title.pack(pady=(25, 5))

        subtitle = ctk.CTkLabel(
            self,
            text="C++ POWERED ALGORITHM PERFORMANCE ENGINE",
            text_color="gray",
            font=("Arial", 13)
        )
        subtitle.pack(pady=(0, 20))

        input_frame = ctk.CTkFrame(
            self, corner_radius=15
        )
        input_frame.pack(fill="x", padx=60, pady=10)

        ctk.CTkLabel(
            input_frame,
            text="ENTER ARRAY ELEMENTS",
            font=("Arial", 14, "bold")
        ).pack(pady=(15, 5))

        self.array_input = ctk.CTkEntry(
            input_frame,
            width=650,
            height=40,
            placeholder_text="Example: 10, 25, 30, 45, 50"
        )
        self.array_input.pack(pady=8)

        ctk.CTkLabel(
            input_frame,
            text="SEARCH TARGET",
            font=("Arial", 14, "bold")
        ).pack(pady=(8, 5))

        self.target_input = ctk.CTkEntry(
            input_frame,
            width=300,
            height=40,
            placeholder_text="Enter target element"
        )
        self.target_input.pack(pady=8)

        self.analyze_button = ctk.CTkButton(
            input_frame,
            text="RUN COMPARISON",
            width=250,
            height=42,
            font=("Arial", 15, "bold"),
            command=self.analyze
        )
        self.analyze_button.pack(pady=18)

        self.results_frame = ctk.CTkFrame(
            self, corner_radius=15
        )
        self.results_frame.pack(
            fill="both",
            expand=True,
            padx=60,
            pady=15
        )

        ctk.CTkLabel(
            self.results_frame,
            text="PERFORMANCE COMPARISON",
            font=("Arial", 21, "bold")
        ).pack(pady=15)

        self.result_box = ctk.CTkTextbox(
            self.results_frame,
            width=800,
            height=230,
            font=("Consolas", 14),
            corner_radius=10
        )
        self.result_box.pack(pady=10, padx=25)

        self.result_box.insert(
            "end",
            "Enter an array and target to begin analysis."
        )

        self.result_box.configure(state="disabled")

        self.chart_frame = ctk.CTkFrame(
            self.results_frame,
            corner_radius=15
        )
        self.chart_frame.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=15
        )

        self.create_chart()

    def create_chart(self):

        self.figure = Figure(
            figsize=(7, 3),
            dpi=100
        )

        self.ax = self.figure.add_subplot(111)

        self.figure.patch.set_facecolor("#1A1D29")
        self.ax.set_facecolor("#1A1D29")

        self.ax.set_title(
            "Algorithm Comparison",
            color="white",
            fontsize=15,
            fontweight="bold"
        )

        self.ax.set_ylabel(
            "Number of Comparisons",
            color="white"
        )

        self.ax.set_xticks([0, 1])
        self.ax.set_xticklabels(
            ["Linear Search", "Binary Search"],
            color="white"
        )

        self.ax.tick_params(
            axis="y",
            colors="white"
        )

        self.ax.text(
            0.5, 0.5,
            "Run an analysis to view the chart",
            transform=self.ax.transAxes,
            ha="center",
            color="gray",
            fontsize=12
        )

        self.figure.tight_layout()

        self.canvas = FigureCanvasTkAgg(
            self.figure,
            master=self.chart_frame
        )

        self.canvas.draw()

        self.canvas.get_tk_widget().pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

    def update_chart(self, linear, binary):

        self.ax.clear()

        algorithms = [
            "Linear Search",
            "Binary Search"
        ]

        comparisons = [
            linear["comparisons"],
            binary["comparisons"]
        ]

        bars = self.ax.bar(
            algorithms,
            comparisons,
            width=0.45
        )

        self.ax.set_title(
            "Algorithm Comparison",
            color="white",
            fontsize=15,
            fontweight="bold"
        )

        self.ax.set_ylabel(
            "Number of Comparisons",
            color="white"
        )

        self.ax.tick_params(
            axis="x",
            colors="white"
        )

        self.ax.tick_params(
            axis="y",
            colors="white"
        )

        self.ax.set_facecolor("#1A1D29")
        self.figure.patch.set_facecolor("#1A1D29")

        self.ax.grid(
            axis="y",
            linestyle="--",
            alpha=0.2
        )

        for bar, value in zip(bars, comparisons):

            self.ax.text(
                bar.get_x() + bar.get_width() / 2,
                bar.get_height(),
                str(value),
                ha="center",
                va="bottom",
                color="white",
                fontweight="bold"
            )

        self.figure.tight_layout()
        self.canvas.draw()

    def run_cpp(self, filename, arr, target):

        executable = os.path.join(
            self.search_path, filename
        )

        if not os.path.isfile(executable):
            raise FileNotFoundError(
                f"Executable not found: {executable}"
            )

        input_data = (
            f"{len(arr)}\n"
            + " ".join(map(str, arr))
            + f"\n{target}\n"
        )

        process = subprocess.run(
            [executable],
            input=input_data,
            text=True,
            capture_output=True,
            timeout=10
        )

        if process.returncode != 0:
            raise RuntimeError(
                process.stderr or "C++ program failed."
            )

        output = process.stdout.strip().split()

        if len(output) != 3:
            raise RuntimeError(
                "Unexpected output from C++ program: "
                + process.stdout
            )

        return {
            "index": int(output[0]),
            "comparisons": int(output[1]),
            "time": float(output[2])
        }

    def analyze(self):

        try:

            raw_array = self.array_input.get().split(",")

            if not raw_array or any(
                x.strip() == "" for x in raw_array
            ):
                raise ValueError

            arr = [
                int(x.strip())
                for x in raw_array
            ]

            target = int(self.target_input.get())

            linear = self.run_cpp(
                "linear_search.exe", arr, target
            )

            binary = self.run_cpp(
                "binary_search.exe", arr, target
            )

            results_manager.update_searching({
                "array": arr,
                "target": target,
                "linear": linear,
                "binary": binary
            })

            self.result_box.configure(state="normal")
            self.result_box.delete("1.0", "end")

            self.result_box.insert(
                "end",
                "========== INDICFIND RESULTS ==========\n\n"
            )

            self.result_box.insert(
                "end",
                f"Original Array: {arr}\n"
                f"Search Target: {target}\n\n"
            )

            self.result_box.insert(
                "end",
                "---------------------------------------\n"
                "LINEAR SEARCH\n"
                "---------------------------------------\n"
                f"Index: {linear['index']}\n"
                f"Comparisons: {linear['comparisons']}\n"
                f"Average Execution Time: {linear['time']:.2f} ns\n\n"
            )

            self.result_box.insert(
                "end",
                "---------------------------------------\n"
                "BINARY SEARCH\n"
                "---------------------------------------\n"
                f"Index in sorted array: {binary['index']}\n"
                f"Comparisons: {binary['comparisons']}\n"
                f"Average Execution Time: {binary['time']:.2f} ns\n\n"
            )

            self.result_box.insert(
                "end",
                "========== FINAL COMPARISON ==========\n"
            )

            if linear["comparisons"] < binary["comparisons"]:
                winner = "Linear Search"

            elif binary["comparisons"] < linear["comparisons"]:
                winner = "Binary Search"

            else:
                winner = "Both used equal comparisons"

            self.result_box.insert(
                "end",
                f"Comparison Winner: {winner}\n"
            )

            self.result_box.insert(
                "end",
                "Note: Binary Search uses a sorted copy of the array.\n"
            )

            self.result_box.configure(state="disabled")

            self.update_chart(linear, binary)

        except ValueError:

            self.show_error(
                "Please enter valid integer values."
            )

        except (
            OSError,
            RuntimeError,
            subprocess.SubprocessError
        ) as error:

            self.show_error(str(error))

    def show_error(self, message):

        self.result_box.configure(state="normal")
        self.result_box.delete("1.0", "end")
        self.result_box.insert("end", "ERROR:\n" + message)
        self.result_box.configure(state="disabled")
