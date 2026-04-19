import pandas as pd


class DatasetLoader:
    def __init__(self):
        self.dataset = None

    def load_csv(self, file):
        self.dataset = pd.read_csv(file)
        return self.dataset

    def get_shape(self):
        return self.dataset.shape if self.dataset is not None else (0, 0)

    def get_columns(self):
        return list(self.dataset.columns) if self.dataset is not None else []

    def get_dtypes(self):
        return self.dataset.dtypes if self.dataset is not None else None

    def preview(self, n=5):
        return self.dataset.head(n) if self.dataset is not None else None