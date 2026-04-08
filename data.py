import pandas as pd
import dotenv
import os

dotenv.load_dotenv()
data_url = os.getenv('data_url')

def load_data():
    return pd.read_csv(data_url)

def print_data(df):
    df_columns = df.columns
    max = len(df_columns)
    while True:
        for i, column in enumerate(df_columns):
          print(f'{i+1}. {column}')
        print(f'{max+1}. Full Rows')
        x = int(input("pick column: "))
        if x == 0:
            break
        elif x == max+1:
            for rows in df.head(5).iterrows():
                print(rows)
        else:
            x -= 1
            for rows in df[[df_columns[x]]].head(5).itertuples(index=False):
                print(rows[0])
    return 1
