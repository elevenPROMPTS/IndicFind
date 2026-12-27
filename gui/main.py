
import customtkinter as ctk

from searching_gui import SearchingAnalyzer
from sorting_gui import SortingAnalyzer
from string_matching_gui import StringMatchingAnalyzer
from performance_dashboard import PerformanceDashboard


class IndicFindApp(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("INDICFIND - Algorithm Performance Analyzer")
        self.geometry("1000x700")
        self.configure(fg_color="#101522")

        self.create_dashboard()

    def create_dashboard(self):

        title = ctk.CTkLabel(
            self,
            text="INDICFIND",
            font=("Arial", 42, "bold"),
            text_color="#38BDF8"
        )
        title.pack(pady=(45, 5))

        subtitle = ctk.CTkLabel(
            self,
            text="ALGORITHM PERFORMANCE ANALYZER",
            font=("Arial", 18, "bold"),
            text_color="#AAB4C5"
        )
        subtitle.pack(pady=(0, 35))

        button_frame = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )
        button_frame.pack(pady=10)

        button_style = {
            "width": 350,
            "height": 55,
            "font": ("Arial", 16, "bold"),
            "fg_color": "#1E3A5F",
            "hover_color": "#0284C7",
            "corner_radius": 12
        }

        ctk.CTkButton(
            button_frame,
            text="Searching Analyzer",
            command=self.open_searching,
            **button_style
        ).pack(pady=12)

        ctk.CTkButton(
            button_frame,
            text="Sorting Analyzer",
            command=self.open_sorting,
            **button_style
        ).pack(pady=12)

        ctk.CTkButton(
            button_frame,
            text="String Matching Analyzer",
            command=self.open_string_matching,
            **button_style
        ).pack(pady=12)

        ctk.CTkButton(
            button_frame,
            text="Performance Dashboard",
            command=self.open_performance_dashboard,
            **button_style
        ).pack(pady=12)

        ctk.CTkButton(
            button_frame,
            text="Run All Analyzers",
            command=self.run_all_analyzers,
            **button_style
        ).pack(pady=12)

        footer = ctk.CTkLabel(
            self,
            text="INDICFIND | Designed for Algorithm Analysis",
            font=("Arial", 12),
            text_color="#64748B"
        )
        footer.pack(side="bottom", pady=20)

    def open_searching(self):
        SearchingAnalyzer(self)

    def open_sorting(self):
        SortingAnalyzer(self)

    def open_string_matching(self):
        StringMatchingAnalyzer(self)

    def open_performance_dashboard(self):
        PerformanceDashboard(self)

    def run_all_analyzers(self):
        self.open_searching()
        self.open_sorting()
        self.open_string_matching()


if __name__ == "__main__":
    app = IndicFindApp()
    app.mainloop()
