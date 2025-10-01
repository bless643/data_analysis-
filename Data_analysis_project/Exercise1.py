# Exercise1: create a set of random dirty data through pythonlibary, i will then clean, analyse and visualise data 
# Tools: python libary, pandas data frame and matplotlib for data visulisation 
# import libaries 
import pandas as pd 
import matplotlib.pyplot as plt



# Import libraries
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np



dictz = {
    "Name": ["Alice", "Bob","Charlie", "David", "Blessing", None, "Frank", "Alice", "Grace", "  Henry     ","Alice"],
    "Age" : [25, 30, None, 22, 35, 29,-5, 40, 28, 300, 25],
    "Salary" : [50000, 54000, 58000, None, 62000, 59000, 0, 60000, None, 1000000,50000]


}


df_dirty= pd.DataFrame(dictz)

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
df_dirty = df_dirty.drop_duplicates()
#print(df_dirty)
# if a method argument(drop_duplicate) is not saved in a variable and is printed, it will display the effect of the method 
#but will never be saved for future use 

# handle missing values 
#fillna and dropna 

df_dirty = df_dirty.fillna({"Salary": df_dirty["Salary"].mean(), "Name": "unknown", "Age": df_dirty["Age"].median()})
print(df_dirty)

df_dirty["Salary"] = df_dirty["Salary"].fillna(df_dirty["Salary"].mean())
print(df_dirty)

#for salary it is mean 
# for age it is median 

df_dirty["Age"] = df_dirty["Age"].fillna(df_dirty["Age"].median())
print(df_dirty)

# drop any rows that have no value 
#df_dirty = df_dirty.dropna()
#print(df_dirty)

# change data types 

df_dirty["Age"] = df_dirty["Age"].astype(int)
print(df_dirty)



clean_data = df_dirty
#so any data that is unrealistic will be dropped 

clean_data = clean_data[(clean_data["Age"] > 0) & (clean_data["Age"] < 100)]
print(clean_data)
 # it going to remove the -5 and the entire data 
print(clean_data.columns)


clean_data = clean_data[clean_data["Salary"] > 50000 ]
print(clean_data)



# i assign clena_data with the edit of age between the values of 0 and 100 and store it in clean_data
# i assing clean_data witht the edit of salaryy less than 50000 and store it in clean data 




# analye the data 
# they methods so you assign them to variable are just print them 
print(clean_data["Age"].describe())


higest_salary = clean_data["Salary"].max()
print(higest_salary)



#lowest_salary 
lowest_salary = clean_data["Salary"].min()
print(lowest_salary)


#youngest_person 
youngest_age = clean_data["Age"].min()
print(youngest_age)


#oldest_person
oldest_age = clean_data["Age"].min()
print(oldest_age)



#greater than 50 years

greater = clean_data[clean_data["Age"] > 50]
print(greater)




# sum of salalry 
sum_salary = clean_data["Age"].sum()
print(sum_salary)



#plotting salary 

import matplotlib.pyplot as plt 



#first column you mention will be on the x axis 
plt.plot(clean_data["Name"], clean_data["Salary"], color="black", marker="o")
plt.title("salary of employees")
plt.xlabel("Names of employee")
plt.ylabel("Salary")


#plt.annotate(, arrowprops=dict(facecolor='blue'))
    

#plt.xticks(rotation=45, ha='right')


plt.annotate("lowest_salary", xy=("Bob", 54000),
             ha='center',
             fontsize=11,
             fontweight='bold',
             color='gold',
             bbox=dict(boxstyle="round,pad=0.5", facecolor='darkblue', edgecolor='gold', linewidth=2),
             arrowprops=dict(arrowstyle="fancy,tail_width=0.6", 
                           facecolor='gold', 
                           edgecolor='darkblue',
                           linewidth=2))


plt.annotate("highest_salary", xy=("David", 167875),
             ha='center',
             fontsize=11,
             fontweight='bold',
             color='gold',
             bbox=dict(boxstyle="round,pad=0.5", facecolor='darkblue', edgecolor='gold', linewidth=2),
             arrowprops=dict(arrowstyle="fancy,tail_width=0.6", 
                           facecolor='gold', 
                           edgecolor='darkblue',
                           linewidth=2))






plt.annotate("salalry_rise", xy=("Grace", 167875), xytext=("Alice", 60000),
             ha='left',
             fontsize=11,
             fontweight='bold',
             color='gold',
             bbox=dict(boxstyle="round,pad=0.5", facecolor='darkblue', edgecolor='gold', linewidth=2),
             arrowprops=dict(arrowstyle="fancy,tail_width=0.6", 
                           facecolor='gold', 
                           edgecolor='darkblue',
                           connectionstyle="arc3,rad=0.1",
                           linewidth=2))


plt.show()


