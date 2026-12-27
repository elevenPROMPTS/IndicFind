
import customtkinter as ctk
import subprocess
import matplotlib.pyplot as plt

from results_manager import results_manager
from pathlib import Path
from tkinter import messagebox
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


class SortingAnalyzer(ctk.CTkToplevel):

    def __init__(self, parent):
        super().__init__(parent)

        self.title("IndicFind | Sorting Analyzer")
        self.geometry("1250x850")
        self.minsize(1050, 750)
        self.configure(fg_color="#0B1120")

        self.sorting_dir = Path(__file__).resolve().parent.parent / "sorting"

        self.algorithms = {
            "Bubble Sort": "bubble_sort.exe",
            "Heap Sort": "heap_sort.exe",
            "Insertion Sort": "insertion_sort.exe",
            "Merge Sort": "merge_sort.exe",
            "Quick Sort": "quick_sort.exe",
            "Selection Sort": "selection_sort.exe"
        }

        self.results = {}
        self.canvas = None

        self.create_widgets()

    def create_widgets(self):

        # Header
        header = ctk.CTkFrame(self, fg_color="transparent")
        header.pack(fill="x", padx=35, pady=(25, 5))

        ctk.CTkLabel(
            header,
            text="INDICFIND",
            font=("Arial", 15, "bold"),
            text_color="#38BDF8"
        ).pack(anchor="w")

        ctk.CTkLabel(
            header,
            text="Sorting Performance Analyzer",
            font=("Arial", 28, "bold"),
            text_color="#F1F5F9"
        ).pack(anchor="w", pady=(5, 0))

        ctk.CTkLabel(
            header,
            text="Analyze and compare six fundamental sorting algorithms.",
            font=("Arial", 13),
            text_color="#94A3B8"
        ).pack(anchor="w", pady=(4, 0))

        # Input section
        input_frame = ctk.CTkFrame(
            self,
            fg_color="#172033",
            corner_radius=15
        )
        input_frame.pack(fill="x", padx=35, pady=18)

        ctk.CTkLabel(
            input_frame,
            text="INPUT ARRAY",
            font=("Arial", 13, "bold"),
            text_color="#38BDF8"
        ).pack(anchor="w", padx=20, pady=(16, 5))

        self.array_entry = ctk.CTkEntry(
            input_frame,
            height=43,
            font=("Arial", 14),
            placeholder_text="12, 5, 89, 34, 67, 23, 90, 45, 11, 78",
            border_color="#334155",
            fg_color="#0B1120"
        )
        self.array_entry.pack(
            fill="x",
            padx=20,
            pady=8
        )

        self.analyze_button = ctk.CTkButton(
            input_frame,
            text="RUN SORTING ANALYSIS",
            height=42,
            width=230,
            font=("Arial", 13, "bold"),
            fg_color="#0284C7",
            hover_color="#0369A1",
            command=self.run_analysis
        )
        self.analyze_button.pack(
            anchor="w",
            padx=20,
            pady=(5, 18)
        )

        # Summary section
        self.summary_frame = ctk.CTkFrame(
            self,
            fg_color="#172033",
            corner_radius=15,
            height=100
        )
        self.summary_frame.pack(
            fill="x",
            padx=35,
            pady=(0, 15)
        )
        self.summary_frame.pack_propagate(False)

        self.summary_label = ctk.CTkLabel(
            self.summary_frame,
            text="Run an analysis to see performance highlights.",
            font=("Arial", 16, "bold"),
            text_color="#CBD5E1"
        )
        self.summary_label.pack(
            expand=True,
            padx=15
        )

        # Results section
        content = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )
        content.pack(
            fill="both",
            expand=True,
            padx=35,
            pady=(0, 20)
        )

        results_frame = ctk.CTkFrame(
            content,
            fg_color="#172033",
            corner_radius=15
        )
        results_frame.pack(
            side="left",
            fill="both",
            expand=True,
            padx=(0, 10)
        )

        ctk.CTkLabel(
            results_frame,
            text="DETAILED RESULTS",
            font=("Arial", 14, "bold"),
            text_color="#38BDF8"
        ).pack(anchor="w", padx=18, pady=(15, 8))

        self.output = ctk.CTkTextbox(
            results_frame,
            font=("Consolas", 12),
            fg_color="#0B1120",
            text_color="#E2E8F0",
            corner_radius=10,
            wrap="word"
        )
        self.output.pack(
            fill="both",
            expand=True,
            padx=12,
            pady=(0, 12)
        )

        self.output.insert(
            "end",
            "Your sorting results will appear here.\n\n"
            "Enter an array and click RUN SORTING ANALYSIS."
        )

        chart_frame = ctk.CTkFrame(
            content,
            fg_color="#172033",
            corner_radius=15
        )
        chart_frame.pack(
            side="right",
            fill="both",
            expand=True,
            padx=(10, 0)
        )

        ctk.CTkLabel(
            chart_frame,
            text="PERFORMANCE VISUALIZATION",
            font=("Arial", 14, "bold"),
            text_color="#38BDF8"
        ).pack(anchor="w", padx=15, pady=(15, 5))

        self.chart_frame = ctk.CTkFrame(
            chart_frame,
            fg_color="transparent"
        )
        self.chart_frame.pack(
            fill="both",
            expand=True,
            padx=8,
            pady=8
        )

    def run_analysis(self):

        raw_input = self.array_entry.get().strip()

        if not raw_input:
            messagebox.showerror(
                "Input Error",
                "Please enter array elements."
            )
            return

        try:
            values = [
                int(item.strip())
                for item in raw_input.split(",")
            ]

            if not values or any(item == "" for item in raw_input.split(",")):
                raise ValueError

        except ValueError:
            messagebox.showerror(
                "Input Error",
                "Enter valid integers separated by commas."
            )
            return

        self.analyze_button.configure(
            state="disabled",
            text="ANALYZING..."
        )
        self.update_idletasks()

        try:
            self.results = {}

            for name, filename in self.algorithms.items():

                exe_path = self.sorting_dir / filename

                if not exe_path.exists():
                    raise FileNotFoundError(
                        f"Executable not found: {filename}"
                    )

                input_data = (
                    str(len(values)) + "\n" +
                    " ".join(map(str, values)) + "\n"
                )

                process = subprocess.run(
                    [str(exe_path)],
                    input=input_data,
                    capture_output=True,
                    text=True,
                    timeout=120
                )

                if process.returncode != 0:
                    raise RuntimeError(
                        f"{name} failed:\n{process.stderr}"
                    )

                output = process.stdout.strip().split()

                if len(output) != len(values) + 3:
                    raise RuntimeError(
                        f"Unexpected output from {name}:\n"
                        f"{process.stdout}"
                    )

                comparisons = int(output[0])
                operations = int(output[1])
                execution_time = float(output[2])
                sorted_array = list(map(int, output[3:]))

                if sorted_array != sorted(values):
                    raise RuntimeError(
                        f"{name} returned an incorrect sorted array."
                    )

                self.results[name] = {
                    "comparisons": comparisons,
                    "operations": operations,
                    "time": execution_time,
                    "sorted": sorted_array
                }

            self.display_results()
            self.display_charts()

            results_manager.update_sorting({
                "array": values,
                "algorithms": self.results.copy()
            })

        except Exception as error:
            messagebox.showerror(
                "Analysis Error",
                str(error)
            )

        finally:
            self.analyze_button.configure(
                state="normal",
                text="RUN SORTING ANALYSIS"
            )

    def display_results(self):

        self.output.delete("1.0", "end")

        self.output.insert(
            "end",
            "INDICFIND SORTING RESULTS\n"
            "========================================\n\n"
        )

        for name, result in self.results.items():

            self.output.insert(
                "end",
                f"{name.upper()}\n"
                f"Comparisons : {result['comparisons']}\n"
                f"Swaps       : {result['operations']}\n"
                f"Time        : {result['time']:.2f} ns\n"
                f"Sorted      : {result['sorted']}\n"
                "----------------------------------------\n"
            )

        valid_results = {
            name: result
            for name, result in self.results.items()
            if result["time"] > 0
        }

        if valid_results:
            fastest = min(
                valid_results,
                key=lambda name: valid_results[name]["time"]
            )

            self.summary_label.configure(
                text=(
                    f"FASTEST MEASURED ALGORITHM: {fastest}\n"
                    f"{valid_results[fastest]['time']:.2f} ns"
                ),
                text_color="#4ADE80"
            )

            self.output.insert(
                "end",
                f"\nFastest measured algorithm: {fastest}\n"
            )
        else:
            self.summary_label.configure(
                text="No valid timing measurements available.",
                text_color="#F87171"
            )

    def display_charts(self):

        for widget in self.chart_frame.winfo_children():
            widget.destroy()

        names = list(self.results.keys())

        times = [
            self.results[name]["time"]
            for name in names
        ]

        comparisons = [
            self.results[name]["comparisons"]
            for name in names
        ]

        operations = [
            self.results[name]["operations"]
            for name in names
        ]

        fig, axes = plt.subplots(
            3, 1,
            figsize=(7, 8)
        )

        fig.patch.set_facecolor("#172033")

        chart_data = [
            (axes[0], times, "Execution Time (ns)"),
            (axes[1], comparisons, "Comparisons"),
            (axes[2], operations, "Swaps / Shifts")
        ]

        for axis, data, heading in chart_data:

            bars = axis.bar(
                names,
                data,
                color="#0EA5E9",
                width=0.65
            )

            axis.set_title(
                heading,
                color="#E2E8F0",
                fontsize=11,
                fontweight="bold",
                pad=9
            )

            axis.tick_params(
                axis="x",
                rotation=20,
                labelsize=8,
                colors="#CBD5E1"
            )

            axis.tick_params(
                axis="y",
                colors="#CBD5E1",
                labelsize=8
            )

            axis.set_facecolor("#0B1120")
            axis.grid(
                axis="y",
                alpha=0.15
            )
            axis.set_axisbelow(True)

            for spine in axis.spines.values():
                spine.set_color("#334155")

            for bar in bars:
                axis.annotate(
                    f"{bar.get_height():.1f}",
                    (
                        bar.get_x() + bar.get_width() / 2,
                        bar.get_height()
                    ),
                    ha="center",
                    va="bottom",
                    color="#E2E8F0",
                    fontsize=7
                )

        fig.tight_layout(pad=2)

        canvas = FigureCanvasTkAgg(
            fig,
            master=self.chart_frame
        )

        canvas.draw()

        canvas.get_tk_widget().pack(
            fill="both",
            expand=True
        )

        self.canvas = canvas

        plt.close(fig)
