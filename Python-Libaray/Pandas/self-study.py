import pandas as pd

# create dataframe 

# df=pd.DataFrame(['Pravin','Om','Harsh','Swaraj'],['Viraj','sonal','shruti','yash'],columns=["Name of Student"])
# print(df)
df=pd.DataFrame(['Pravin','Om','Harsh','Swaraj'],columns=["Name of Student"])
print(df)

# multiple values 

data={
        'Name':['Pravin','Om','Swaraj','Harsh'],
        'Age':[21,22,23,21],
        'Salary':[23000,30000,32000,89911]      
        
}

df=pd.DataFrame(data)
print(df)

print(type(df))