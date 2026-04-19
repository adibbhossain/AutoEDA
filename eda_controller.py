from dataset_loader import DatasetLoader
from data_cleaner import DataCleaner
from stat_analyzer import StatAnalyzer
from correlation_analyzer import CorrelationAnalyzer
from outlier_detector import OutlierDetector
from visualizer import Visualizer
from report_generator import ReportGenerator


class EDAController:
    def __init__(self, file):
        self.loader = DatasetLoader()
        self.dataset = self.loader.load_csv(file)
        self._refresh_modules()

    def _refresh_modules(self):
        self.cleaner = DataCleaner(self.dataset)
        self.analyzer = StatAnalyzer(self.dataset)
        self.correlation = CorrelationAnalyzer(self.dataset)
        self.outlier_detector = OutlierDetector(self.dataset)
        self.visualizer = Visualizer(self.dataset)

    def remove_duplicates(self):
        self.dataset = self.cleaner.remove_duplicates()
        self._refresh_modules()

    def fill_missing_values(self):
        self.dataset = self.cleaner.fill_numeric_missing_with_mean()
        self.cleaner = DataCleaner(self.dataset)
        self.dataset = self.cleaner.fill_categorical_missing_with_mode()
        self._refresh_modules()

    def get_basic_info(self):
        return {
            "shape": self.dataset.shape,
            "columns": list(self.dataset.columns),
            "dtypes": self.dataset.dtypes,
            "preview": self.dataset.head()
        }

    def get_missing_values(self):
        return self.cleaner.missing_values()

    def get_duplicate_count(self):
        return self.cleaner.duplicate_count()

    def get_numerical_summary(self):
        return self.analyzer.numerical_summary()

    def get_categorical_summary(self):
        return self.analyzer.categorical_summary()

    def get_outliers(self):
        return self.outlier_detector.detect_iqr_outliers()

    def get_correlation_matrix(self):
        return self.correlation.correlation_matrix()

    def get_high_correlation_pairs(self, threshold=0.8):
        return self.correlation.high_correlation_pairs(threshold)

    def get_report(self):
        generator = ReportGenerator(
            dataset=self.dataset,
            missing_values=self.get_missing_values(),
            duplicate_count=self.get_duplicate_count(),
            outliers=self.get_outliers(),
            high_corr_pairs=self.get_high_correlation_pairs()
        )
        return generator.generate_text_report()