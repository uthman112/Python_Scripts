import pandas as pd
df = pd.read_csv("1analysis.txt", sep=r"\s+", engine="python",names= ["ID" , "Const", "TimeInterval", "TimeUnit", "Transfer", "TransferUnit", "BitRate", "BitRateUnit", "DataGrams"])
print(df)
df.to_csv("Sorted_Fibre_Data.csv", index = False)
