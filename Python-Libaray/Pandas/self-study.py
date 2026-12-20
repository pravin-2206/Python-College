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

# basic dataframe understanding
value=df.head(2) # display first 2 rows

print(value)

values=df.tail(1) # display last rows
print(values)

#find columns in frame
col=df.columns
print(col)
# find shape of frame 
shap=df.shape
print(shap)

# how to change column name in datafraames

df_chag=df.rename(columns={'Salary':'Monthly-salary'})
print(df_chag)

df.info()

df.describe()


# save and data load from csv 

df.to_csv('test_data.csv',index=False) # save dataframe into csv file

load_df=pd.read_csv('test_data.csv')  # import dataframe (read dataframe)
print(load_df)
# load_df()

