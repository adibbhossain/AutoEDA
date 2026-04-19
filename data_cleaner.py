import pandas as pd


class DataCleaner:
    def __init__(self, dataset: pd.DataFrame):
        self.dataset = dataset

    def missing_values(self):
        return self.dataset.isnull().sum()

    def duplicate_count(self):
        return self.dataset.duplicated().sum()

    def remove_duplicates(self):
        self.dataset = self.dataset.drop_duplicates()
        return self.dataset

    def fill_numeric_missing_with_mean(self):
        numeric_cols = self.dataset.select_dtypes(include=["number"]).columns
        for col in numeric_cols:
            self.dataset[col] = self.dataset[col].fillna(self.dataset[col].mean())
        return self.dataset

    def fill_categorical_missing_with_mode(self):
        categorical_cols = self.dataset.select_dtypes(include=["object", "category"]).columns
        for col in categorical_cols:
            mode_value = self.dataset[col].mode()
            if not mode_value.empty:
                self.dataset[col] = self.dataset[col].fillna(mode_value[0])
        return self.dataset