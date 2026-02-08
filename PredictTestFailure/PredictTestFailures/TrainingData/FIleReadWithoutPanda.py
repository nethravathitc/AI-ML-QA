import csv

import pandas as pd

#with open ("Data1.csv") as csvfile:
#    reader = csv.reader(csvfile)
#    for row in reader:
 #      print(row)

x= {"key1":[10,20,],
    "key2":[33,45],"key3":[3,5]}


print(x["key1"][1])
print(x["key2"][0])

df = pd.DataFrame(x)
print(df["key1"][1])
print(df["key2"][0])

print("-----------")

print(df)
print(df.iloc[0,1])

print("------")
print(df["key1"])

print("---------")
print(df[["key1","key3"]])

df["key4"]= ["A","B"]
print (df)

data = {
    "name": ["Bob", "Alice"],
    "score": [80, 90]
}

df2=pd.DataFrame(data)
df2["Result"]=(df2["score"]>35)

df2["key"]=["A","B"]

print("************")
print(df2)
