class ReportGenerator:
    def __init__(self, dataset, missing_values, duplicate_count, outliers, high_corr_pairs):
        self.dataset = dataset
        self.missing_values = missing_values
        self.duplicate_count = duplicate_count
        self.outliers = outliers
        self.high_corr_pairs = high_corr_pairs

    def generate_text_report(self):
        report = []
        report.append("AutoEDA Report")
        report.append("=" * 50)
        report.append(f"Dataset Shape: {self.dataset.shape}")
        report.append("")

        report.append("Missing Values:")
        report.append(str(self.missing_values))
        report.append("")

        report.append(f"Duplicate Rows: {self.duplicate_count}")
        report.append("")

        report.append("Outlier Counts:")
        report.append(str(self.outliers))
        report.append("")

        report.append("High Correlation Pairs:")
        if self.high_corr_pairs:
            for pair in self.high_corr_pairs:
                report.append(
                    f"{pair['Feature 1']} - {pair['Feature 2']} : {pair['Correlation']}"
                )
        else:
            report.append("No highly correlated feature pairs found.")

        return "\n".join(report)