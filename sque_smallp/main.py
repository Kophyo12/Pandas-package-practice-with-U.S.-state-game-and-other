import csv
import pandas as pd

pandas_csv = pd.read_csv("2018_Central_Park_Squirrel_Census_-_Squirrel_Data.csv")
gray_sqe = len(pandas_csv[pandas_csv["Primary Fur Color"]=="Gray"])
Cinnamon = len(pandas_csv[pandas_csv["Primary Fur Color"]=="Cinnamon"])
black = len(pandas_csv[pandas_csv["Primary Fur Color"]=="Black"])
data_dict = {
    "Fur color": ["gray", "cinnamon", "black"],
    "Count" : [gray_sqe, Cinnamon, black]
}
data = pd.DataFrame(data_dict)
data.to_csv("Primary_fur_color.csv")