import pandas as pd


class CorrelationAnalyzer:
    def __init__(self, dataset: pd.DataFrame):
        self.dataset = dataset

    def correlation_matrix(self):
        numeric_data = self.dataset.select_dtypes(include=["number"])
        if numeric_data.empty:
            return pd.DataFrame()
        return numeric_data.corr()

    def high_correlation_pairs(self, threshold=0.8):
        corr = self.correlation_matrix()
        if corr.empty:
            return []

        pairs = []
        cols = corr.columns

        for i in range(len(cols)):
            for j in range(i + 1, len(cols)):
                value = corr.iloc[i, j]
                if abs(value) >= threshold:
                    pairs.append({
                        "Feature 1": cols[i],
                        "Feature 2": cols[j],
                        "Correlation": round(value, 4)
                    })

        return pairs