import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd


class Visualizer:
    def __init__(self, dataset: pd.DataFrame):
        self.dataset = dataset

    def plot_histogram(self, column):
        fig, ax = plt.subplots(figsize=(8, 4))
        ax.hist(self.dataset[column].dropna(), bins=20)
        ax.set_title(f"Histogram of {column}")
        ax.set_xlabel(column)
        ax.set_ylabel("Frequency")
        return fig

    def plot_boxplot(self, column):
        fig, ax = plt.subplots(figsize=(8, 4))
        sns.boxplot(y=self.dataset[column], ax=ax)
        ax.set_title(f"Boxplot of {column}")
        return fig

    def plot_heatmap(self):
        numeric_data = self.dataset.select_dtypes(include=["number"])
        if numeric_data.empty:
            return None

        fig, ax = plt.subplots(figsize=(10, 6))
        sns.heatmap(numeric_data.corr(), annot=True, cmap="coolwarm", ax=ax)
        ax.set_title("Correlation Heatmap")
        return fig

    def plot_bar_chart(self, column):
        fig, ax = plt.subplots(figsize=(8, 4))
        self.dataset[column].value_counts().plot(kind="bar", ax=ax)
        ax.set_title(f"Bar Chart of {column}")
        ax.set_xlabel(column)
        ax.set_ylabel("Count")
        return fig