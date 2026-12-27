
import customtkinter as ctk
import subprocess
import time
from pathlib import Path
from tkinter import messagebox

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from results_manager import results_manager


class StringMatchingAnalyzer(ctk.CTkToplevel):

    def __init__(self, parent):
        super().__init__(parent)

        self.title("INDICFIND - String Matching Analyzer")
        self.geometry("1100x800")
        self.configure(fg_color="#101522")

        self.string_dir = Path(__file__).resolve().parent.parent / "string_matching"

        self.algorithms = {
            "Naive Search": "naive_search.exe",
            "KMP Search": "kmp_search.exe"
        }

        self.create_interface()

    def create_interface(self):

        title = ctk.CTkLabel(
            self,
            text="STRING MATCHING ANALYZER",
            font=("Arial", 30, "bold"),
            text_color="#38BDF8"
        )
        title.pack(pady=(25, 5))

        subtitle = ctk.CTkLabel(
            self,
            text="NAIVE STRING MATCHING vs KNUTH-MORRIS-PRATT",
            font=("Arial", 14),
            text_color="#AAB4C5"
        )
        subtitle.pack(pady=(0, 25))

        input_frame = ctk.CTkFrame(
            self,
            fg_color="#1E293B",
            corner_radius=15
        )
        input_frame.pack(fill="x", padx=35, pady=10)

        ctk.CTkLabel(
            input_frame,
            text="ENTER TEXT",
            font=("Arial", 14, "bold"),
            text_color="#38BDF8"
        ).pack(anchor="w", padx=20, pady=(15, 5))

        self.text_entry = ctk.CTkEntry(
            input_frame,
            height=40,
            font=("Arial", 14),
            placeholder_text="Enter the text to search in...",
            fg_color="#334155",
            border_color="#38BDF8"
        )
        self.text_entry.pack(fill="x", padx=20, pady=5)

        ctk.CTkLabel(
            input_frame,
            text="ENTER PATTERN",
            font=("Arial", 14, "bold"),
            text_color="#38BDF8"
        ).pack(anchor="w", padx=20, pady=(12, 5))

        self.pattern_entry = ctk.CTkEntry(
            input_frame,
            height=40,
            font=("Arial", 14),
            placeholder_text="Enter the pattern to find...",
            fg_color="#334155",
            border_color="#38BDF8"
        )
        self.pattern_entry.pack(fill="x", padx=20, pady=5)

        run_button = ctk.CTkButton(
            input_frame,
            text="RUN STRING MATCHING ANALYSIS",
            height=45,
            font=("Arial", 15, "bold"),
            fg_color="#0284C7",
            hover_color="#0369A1",
            command=self.run_analysis
        )
        run_button.pack(pady=20)

        results_title = ctk.CTkLabel(
            self,
            text="ALGORITHM COMPARISON RESULTS",
            font=("Arial", 19, "bold"),
            text_color="#38BDF8"
        )
        results_title.pack(pady=(15, 5))

        self.results_box = ctk.CTkTextbox(
            self,
            height=210,
            font=("Consolas", 12),
            fg_color="#1E293B",
            text_color="#E2E8F0",
            corner_radius=12
        )
        self.results_box.pack(fill="x", padx=35, pady=10)

        self.chart_frame = ctk.CTkFrame(
            self,
            fg_color="#101522"
        )
        self.chart_frame.pack(fill="both", expand=True, padx=20, pady=10)

    def run_cpp(self, executable, text, pattern):

        exe_path = self.string_dir / executable

        if not exe_path.exists():
            raise FileNotFoundError(
                f"{executable} not found. Compile the C++ file first."
            )

        input_data = f"{text}\n{pattern}\n"

        start_time = time.perf_counter_ns()

        process = subprocess.run(
            [str(exe_path)],
            input=input_data,
            capture_output=True,
            text=True,
            timeout=30
        )

        elapsed_time = time.perf_counter_ns() - start_time

        if process.returncode != 0:
            raise RuntimeError(process.stderr or "C++ program failed.")

        lines = process.stdout.strip().splitlines()

        if len(lines) < 2:
            raise ValueError(
                f"Unexpected output from {executable}: {process.stdout}"
            )

        indices = [int(x) for x in lines[0].split()]
        metrics = [int(x) for x in lines[1].split()]

        if len(metrics) != 2:
            raise ValueError("Invalid comparison output.")

        matches, comparisons = metrics

        if len(indices) != matches:
            raise ValueError("Match count does not match the reported indices.")

        return {
            "indices": indices,
            "matches": matches,
            "comparisons": comparisons,
            "time": elapsed_time
        }

    def run_analysis(self):

        text = self.text_entry.get()
        pattern = self.pattern_entry.get()

        if not text or not pattern:
            messagebox.showerror(
                "Input Error",
                "Please enter both text and pattern."
            )
            return

        if len(pattern) > len(text):
            messagebox.showerror(
                "Input Error",
                "Pattern cannot be longer than text."
            )
            return

        try:

            naive = self.run_cpp(
                "naive_search.exe",
                text,
                pattern
            )

            kmp = self.run_cpp(
                "kmp_search.exe",
                text,
                pattern
            )

            self.display_results(naive, kmp)
            self.display_charts(naive, kmp)

            # SAVE RESULTS FOR PERFORMANCE DASHBOARD
            results_manager.update_string_matching({
                "text": text,
                "pattern": pattern,
                "naive": naive,
                "kmp": kmp
            })

        except Exception as error:

            messagebox.showerror(
                "Analysis Error",
                str(error)
            )

    def display_results(self, naive, kmp):

        self.results_box.delete("1.0", "end")

        output = """
========== INDICFIND STRING MATCHING RESULTS ==========

NAIVE STRING MATCHING
----------------------------------------
Matches Found: {}
Match Indices: {}
Character Comparisons: {}
Execution Time: {} ns

KMP STRING MATCHING
----------------------------------------
Matches Found: {}
Match Indices: {}
Character Comparisons: {}
Execution Time: {} ns

========== FINAL COMPARISON ==========
""".format(
            naive["matches"],
            naive["indices"],
            naive["comparisons"],
            naive["time"],
            kmp["matches"],
            kmp["indices"],
            kmp["comparisons"],
            kmp["time"]
        )

        if naive["comparisons"] < kmp["comparisons"]:
            winner = "Naive Search"
        elif kmp["comparisons"] < naive["comparisons"]:
            winner = "KMP Search"
        else:
            winner = "Tie"

        if naive["time"] < kmp["time"]:
            time_winner = "Naive Search"
        elif kmp["time"] < naive["time"]:
            time_winner = "KMP Search"
        else:
            time_winner = "Tie"

        output += f"""
Fewer Comparisons: {winner}
Faster Measured Execution: {time_winner}
=======================================================
"""

        self.results_box.insert("1.0", output)

    def display_charts(self, naive, kmp):

        for widget in self.chart_frame.winfo_children():
            widget.destroy()

        figure = Figure(
            figsize=(9, 3.4),
            dpi=100,
            facecolor="#101522"
        )

        algorithms = ["Naive Search", "KMP Search"]

        ax1 = figure.add_subplot(121)
        ax1.set_facecolor("#1E293B")

        ax1.bar(
            algorithms,
            [naive["comparisons"], kmp["comparisons"]],
            color=["#38BDF8", "#0EA5E9"]
        )

        ax1.set_title(
            "Character Comparisons",
            color="white",
            fontsize=11
        )

        ax1.tick_params(colors="white", labelrotation=10)
        ax1.set_ylabel("Comparisons", color="white")

        ax2 = figure.add_subplot(122)
        ax2.set_facecolor("#1E293B")

        ax2.bar(
            algorithms,
            [naive["time"], kmp["time"]],
            color=["#38BDF8", "#0EA5E9"]
        )

        ax2.set_title(
            "Execution Time",
            color="white",
            fontsize=11
        )

        ax2.tick_params(colors="white", labelrotation=10)
        ax2.set_ylabel("Nanoseconds", color="white")

        for axis in [ax1, ax2]:
            axis.spines["bottom"].set_color("#64748B")
            axis.spines["left"].set_color("#64748B")
            axis.spines["top"].set_visible(False)
            axis.spines["right"].set_visible(False)
            axis.yaxis.label.set_color("white")

        figure.tight_layout(pad=2)

        canvas = FigureCanvasTkAgg(
            figure,
            master=self.chart_frame
        )

        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)
