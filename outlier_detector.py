import pandas as pd


class OutlierDetector:
    def __init__(self, dataset: pd.DataFrame):
        self.dataset = dataset

    def detect_iqr_outliers(self):
        results = {}
        numeric_cols = self.dataset.select_dtypes(include=["number"]).columns

        for col in numeric_cols:
            q1 = self.dataset[col].quantile(0.25)
            q3 = self.dataset[col].quantile(0.75)
            iqr = q3 - q1

            lower = q1 - 1.5 * iqr
            upper = q3 + 1.5 * iqr

            outliers = self.dataset[(self.dataset[col] < lower) | (self.dataset[col] > upper)]
            results[col] = len(outliers)

        return results