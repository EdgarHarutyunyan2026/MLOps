import pandas as pd

names = ["Jhon","Jane","Ford"]
ages = [25,30,27]

series_with_name  = pd.Series(ages,index=names)

# print(series_with_name)


data = {
    "Bob" : ["I like That" , "That was awful"],
    "Sub" : ["Pretty Good" , "Tasty"]
}

dataframe = pd.DataFrame(
    data,
    index=["Produc A","Product B"]
)

print(dataframe)

data = [20,30,40]
series = pd.Series(
    data,
    index=['A','B','C'],
    name="Prosuct"  
)

# print(series)
# print(series.name)