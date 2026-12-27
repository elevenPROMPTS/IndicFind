
import customtkinter as ctk

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from results_manager import results_manager


class PerformanceDashboard(ctk.CTkToplevel):

    def __init__(self, parent):
        super().__init__(parent)

        self.title("IndicFind | Performance Dashboard")
        self.geometry("1250x900")
        self.configure(fg_color="#101522")

        self.create_interface()
        self.refresh_dashboard()

    def create_interface(self):

        title = ctk.CTkLabel(
            self,
            text="PERFORMANCE DASHBOARD",
            font=("Arial", 30, "bold"),
            text_color="#38BDF8"
        )
        title.pack(pady=(20, 5))

        subtitle = ctk.CTkLabel(
            self,
            text="CENTRALIZED ALGORITHM PERFORMANCE OVERVIEW",
            font=("Arial", 13),
            text_color="#AAB4C5"
        )
        subtitle.pack(pady=(0, 15))

        self.summary_frame = ctk.CTkFrame(
            self,
            fg_color="#1E293B",
            corner_radius=15
        )
        self.summary_frame.pack(fill="x", padx=30, pady=10)

        self.summary_label = ctk.CTkLabel(
            self.summary_frame,
            text="Analyzed Algorithms: 0 / 10",
            font=("Arial", 20, "bold"),
            text_color="#38BDF8"
        )
        self.summary_label.pack(pady=15)

        self.status_frame = ctk.CTkFrame(
            self,
            fg_color="#1E293B",
            corner_radius=15
        )
        self.status_frame.pack(fill="x", padx=30, pady=10)

        self.status_labels = {}

        categories = [
            ("Searching", "searching"),
            ("Sorting", "sorting"),
            ("String Matching", "string_matching")
        ]

        for title_text, key in categories:

            label = ctk.CTkLabel(
                self.status_frame,
                text=f"{title_text}: Pending",
                font=("Arial", 14, "bold"),
                text_color="#AAB4C5"
            )
            label.pack(anchor="w", padx=20, pady=7)

            self.status_labels[key] = label

        self.refresh_button = ctk.CTkButton(
            self,
            text="REFRESH DASHBOARD",
            width=220,
            height=40,
            font=("Arial", 14, "bold"),
            fg_color="#0284C7",
            hover_color="#0369A1",
            command=self.refresh_dashboard
        )
        self.refresh_button.pack(pady=12)

        self.results_box = ctk.CTkTextbox(
            self,
            height=220,
            font=("Consolas", 12),
            fg_color="#1E293B",
            text_color="#E2E8F0"
        )
        self.results_box.pack(
            fill="x",
            padx=30,
            pady=10
        )

        self.chart_frame = ctk.CTkFrame(
            self,
            fg_color="#1E293B",
            corner_radius=15
        )
        self.chart_frame.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=10
        )

    def refresh_dashboard(self):

        data = results_manager.get_all_results()

        searching = data["searching"]
        sorting = data["sorting"]
        string_matching = data["string_matching"]

        completed = 0

        if searching:
            completed += 2
            self.status_labels["searching"].configure(
                text="Searching: Completed",
                text_color="#4ADE80"
            )
        else:
            self.status_labels["searching"].configure(
                text="Searching: Pending",
                text_color="#AAB4C5"
            )

        if sorting:
            completed += 6
            self.status_labels["sorting"].configure(
                text="Sorting: Completed",
                text_color="#4ADE80"
            )
        else:
            self.status_labels["sorting"].configure(
                text="Sorting: Pending",
                text_color="#AAB4C5"
            )

        if string_matching:
            completed += 2
            self.status_labels["string_matching"].configure(
                text="String Matching: Completed",
                text_color="#4ADE80"
            )
        else:
            self.status_labels["string_matching"].configure(
                text="String Matching: Pending",
                text_color="#AAB4C5"
            )

        self.summary_label.configure(
            text=f"Analyzed Algorithms: {completed} / 10"
        )

        self.display_summary(
            searching,
            sorting,
            string_matching
        )

        self.display_charts(
            searching,
            sorting,
            string_matching
        )

    def display_summary(self, searching, sorting, string_matching):

        self.results_box.delete("1.0", "end")

        output = """
========== INDICFIND PERFORMANCE REPORT ==========

"""

        if searching:

            output += f"""
SEARCHING
----------------------------------------
Input Array: {searching['array']}
Target: {searching['target']}

Linear Search:
Comparisons: {searching['linear']['comparisons']}
Time: {searching['linear']['time']:.2f} ns

Binary Search:
Comparisons: {searching['binary']['comparisons']}
Time: {searching['binary']['time']:.2f} ns

"""

        else:
            output += "SEARCHING: No analysis available.\n\n"

        if sorting:

            output += f"""
SORTING
----------------------------------------
Input Array: {sorting['array']}

"""

            for name, result in sorting["algorithms"].items():

                output += (
                    f"{name}: "
                    f"{result['comparisons']} comparisons | "
                    f"{result['time']:.2f} ns\n"
                )

        else:
            output += "\nSORTING: No analysis available.\n"

        if string_matching:

            output += f"""
STRING MATCHING
----------------------------------------
Text: {string_matching['text']}
Pattern: {string_matching['pattern']}

Naive Search:
Comparisons: {string_matching['naive']['comparisons']}
Matches: {string_matching['naive']['matches']}

KMP Search:
Comparisons: {string_matching['kmp']['comparisons']}
Matches: {string_matching['kmp']['matches']}

"""

        else:
            output += "\nSTRING MATCHING: No analysis available.\n"

        output += "\n================================================"

        self.results_box.insert("1.0", output)

    def display_charts(self, searching, sorting, string_matching):

        for widget in self.chart_frame.winfo_children():
            widget.destroy()

        figure = Figure(
            figsize=(12, 4.5),
            dpi=100,
            facecolor="#1E293B"
        )

        ax1 = figure.add_subplot(121)
        ax2 = figure.add_subplot(122)

        ax1.set_facecolor("#0B1120")
        ax2.set_facecolor("#0B1120")

        names = []
        comparisons = []
        times = []

        if searching:

            names.extend(["Linear", "Binary"])

            comparisons.extend([
                searching["linear"]["comparisons"],
                searching["binary"]["comparisons"]
            ])

            times.extend([
                searching["linear"]["time"],
                searching["binary"]["time"]
            ])

        if sorting:

            for name, result in sorting["algorithms"].items():

                names.append(name.replace(" Sort", ""))

                comparisons.append(result["comparisons"])
                times.append(result["time"])

        if string_matching:

            names.extend(["Naive", "KMP"])

            comparisons.extend([
                string_matching["naive"]["comparisons"],
                string_matching["kmp"]["comparisons"]
            ])

            times.extend([
                string_matching["naive"]["time"],
                string_matching["kmp"]["time"]
            ])

        if names:

            # Algorithm comparison chart
            bars1 = ax1.bar(
                names,
                comparisons
            )

            ax1.bar_label(
                bars1,
                padding=3,
                color="white",
                fontsize=8
            )

            # Execution time chart
            # Logarithmic scale makes large and small
            # execution times visible together.
            safe_times = [
                max(float(value), 1.0)
                for value in times
            ]

            bars2 = ax2.bar(
                names,
                safe_times
            )

            ax2.set_yscale("log")

            ax2.bar_label(
                bars2,
                labels=[f"{value:.2g}" for value in times],
                padding=3,
                color="white",
                fontsize=7
            )

            # Axis formatting
            for ax in (ax1, ax2):

                ax.tick_params(
                    axis="x",
                    rotation=55,
                    colors="white",
                    labelsize=8
                )

                ax.tick_params(
                    axis="y",
                    colors="white"
                )

                ax.grid(
                    axis="y",
                    alpha=0.15
                )

                ax.set_axisbelow(True)

                for spine in ax.spines.values():
                    spine.set_color("#334155")

            ax1.set_title(
                "Algorithm Comparisons",
                color="white",
                fontsize=12,
                pad=12
            )

            ax2.set_title(
                "Measured Execution Time (Log Scale)",
                color="white",
                fontsize=12,
                pad=12
            )

            ax1.set_ylabel(
                "Number of Comparisons",
                color="white"
            )

            ax2.set_ylabel(
                "Execution Time (Nanoseconds)",
                color="white"
            )

        else:

            ax1.text(
                0.5, 0.5,
                "Run an analyzer to view results",
                ha="center",
                va="center",
                color="white",
                transform=ax1.transAxes
            )

            ax2.text(
                0.5, 0.5,
                "Run an analyzer to view results",
                ha="center",
                va="center",
                color="white",
                transform=ax2.transAxes
            )

        figure.tight_layout(pad=2)

        canvas = FigureCanvasTkAgg(
            figure,
            master=self.chart_frame
        )

        canvas.draw()

        canvas.get_tk_widget().pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )
