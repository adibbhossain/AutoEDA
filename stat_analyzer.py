import pandas as pd


class StatAnalyzer:
    def __init__(self, dataset: pd.DataFrame):
        self.dataset = dataset

    def numerical_summary(self):
        numeric_df = self.dataset.select_dtypes(include=["number"])
        if numeric_df.empty:
            return pd.DataFrame()
        return numeric_df.describe().T

    def categorical_summary(self):
        categorical_df = self.dataset.select_dtypes(include=["object", "category"])
        if categorical_df.empty:
            return pd.DataFrame()
        return categorical_df.describe().T

    def data_types(self):
        return self.dataset.dtypes