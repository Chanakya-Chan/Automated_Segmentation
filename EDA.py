import polars as pl
import matplotlib.pyplot as plt
import seaborn as sns
# from exception import ValueError

class EDA:
    def __init__(self, data: pl.DataFrame):
        self.data = data

    def null_values(self):
        null_data = self.data.null_count()
        # sns.barplot(null_data.sort(descending=True, nulls_last=True))
        # plt.title("Null Values in Descending Order")
        # plt.show()
        print(null_data)
        del null_data

    def unique_values(self):
        print(pl.nunique().sum())

    def cardinality_by_feature(self, feat1: str, feat2: str):
        try:
            cardinality = self.data.group_by(feat1)[feat2].nunique()
            pass
        except ValueError:
            raise ValueError("Enter correct feature names")

    def barplot(self, feat1: str, feat2: str):
        sns.barplot(x=feat1, y=self.data.group_by(feat1)[feat2].mean(), data=self.data)
        plt.xlabel(feat1)
        plt.ylabel(feat2)
        sns.plot()

    def correlation_map(self):
        plt.figure(figsize=(12,9))
        fig = sns.heatmap(self.churn_corr, linecolor='black', cmap='Blues', fmt='.2f')
        plt.title("Correlation between Numerical Features")
        plt.show()