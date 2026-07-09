import pandas

pd=pandas.read_csv('demo.csv')
data = pandas.DataFrame(pd)
print(data.to_string())