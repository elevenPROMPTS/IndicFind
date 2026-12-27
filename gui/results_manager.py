
class ResultsManager:
    def __init__(self):
        self.searching = None
        self.sorting = None
        self.string_matching = None

    def update_searching(self, results):
        self.searching = results

    def update_sorting(self, results):
        self.sorting = results

    def update_string_matching(self, results):
        self.string_matching = results

    def get_all_results(self):
        return {
            "searching": self.searching,
            "sorting": self.sorting,
            "string_matching": self.string_matching
        }


# One shared instance for the entire application
results_manager = ResultsManager()
