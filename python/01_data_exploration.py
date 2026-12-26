import pandas as pd
import os

folder = "dataset/Raw"

for file in os.listdir(folder):

    if file.endswith(".csv"):

        path = os.path.join(folder, file)

        df = pd.read_csv(path)

        print("\n--------------------------")
        print("FILE:", file)
        print("Rows and Columns:", df.shape)
        print("Column Names:", list(df.columns))
        print("Missing Values:", df.isnull().sum().sum())
