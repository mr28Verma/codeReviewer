import pandas as pd

def load_dataset():

    dataset = pd.read_csv("dataset/code_dataset.csv")
    return dataset


data = load_dataset()