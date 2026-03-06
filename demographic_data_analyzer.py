# Complete Demographic Data Analysis Code
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

class DemographicDataAnalyzer:
    def __init__(self, dataframe):
        self.dataframe = dataframe

    def get_gender_counts(self):
        return self.dataframe['gender'].value_counts()

    def average_age(self):
        return self.dataframe['age'].mean()

    def population_over_60(self):
        return self.dataframe[self.dataframe['age'] > 60].count()

    def plot_gender_distribution(self):
        sns.countplot(x='gender', data=self.dataframe)
        plt.title('Gender Distribution')
        plt.show()

# Example Usage
if __name__ == '__main__':
    # Load data
    data = pd.read_csv('demographic_data.csv')
    analyzer = DemographicDataAnalyzer(data)
    print(analyzer.get_gender_counts())
    print(analyzer.average_age())
    analyzer.plot_gender_distribution()
