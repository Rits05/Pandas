#create the dataframe
'''import pandas as pd
data={
    "Name":['ram','shyam','rohit'],
    "Age":[10,20,30,],
    "City":['nagpur','mumbai','delhi']
}

df=pd.DataFrame(data)
print(df)

#df.to_csv("output.csv", index=False)
#df.to_excel("output.xlsx", index=False)
#df.to_json("output.json", index=False)
'''

#why do we need to explore data
'''
1- understand the data set
2-identify the problem
3-plan next step'''

#how to write row
#head(n) ->by deafult return starting 5 row
# tail() ->by default return ending 5 row

'''import pandas as pd
df=pd.read_csv("company-sales.csv",encoding="latin1")
print("Display 5 row of first ")
print(df.head(7))
print("Display 5 row of last ")
print(df.tail())
'''