# Exercise1: create a set of random dirty data through pythonlibary, i will then clean, analyse and visualise data 
# Tools: python libary, pandas data frame and matplotlib for data visulisation 
# import libaries 
import pandas as pd 
import matplotlib.pyplot as plt




dict = {
    "Name": ["Alice", "Bob","Charlie", "David", "Blessing", None, "Frank", "Alice", "Grace", "  Henry     ","Alice"],
    "Age" : [25, 30, None, 22, 35, 29,-5, 40, 28, 300, 25],
    "Salary" : [50000, 54000, 58000, None, 62000, 59000, 0, 60000, None, 1000000,50000]


}


df_dirty= pd.DataFrame(dict)

print(df_dirty)



# clean up the data 
#drop white space
# it strips the white space of name agae and salary (columns)
df_dirty.columns = df_dirty.columns.str.strip()


# it strips the white space of the name data.
df_dirty["Name"] = df_dirty["Name"].str.strip()
#df_dirty["Salary"] = df_dirty["Salary"].str.strip()
# not point striping intergers intergers dont have white space



# drop duplicates
#dropping rows 
df_dirty = df_dirty.drop_duplicates()
#print(df_dirty)


# handle missing values 
#fillna and dropna 

df_dirty["Salary"] = df_dirty["Salary"].fillna(df_dirty["Salary"].mean())
print(df_dirty)

#for salary it is mean 
# for age it is median 

df_dirty["Age"] = df_dirty["Age"].fillna(df_dirty["Age"].median())
print(df_dirty)