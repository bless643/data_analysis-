# machine learning is when we teach computer to learn from data and make predictions and decision without being explicitly programmed 
# in noraml programming you write rules ---- Computer follows them
# in ML : you give examples(data with answers), the computer firgures out the rules itself 
#machine learning is not give a rule you only give hom data to study it 

#why we need it 

# data is to latge for humans to process  manually
# rules are not always clear(exclusive)
# machine learning can adapt 
# how do we learn ,achine learning 4 steps

#1 learn in concepts
#2 try it in code on a tiny data set
# do a mini project 
# reflect and move on 


# supervised learning - regression and classification 
#linear regression (scikit -learn)

# what is linear Regression
# its is a word for machine learning model that learns a straight -line relationship between x (input) and y (output)

"""import pandas as pd 
from sklearn.linear_model import LinearRegression

# step 1create a tiny dataset

data = {
    "size_sqft": [500, 800, 1000, 1200, 1500],
    "price": [100000, 150000, 180000, 200000, 250000]
}

df = pd.DataFrame(data)

#  step 2 split into x(features) and y (label)
x = df[["size_sqft"]] # feature   what we want to perfom our prediction on
y = df["price"]    # label  the out put the ai will give us

# step 3 : Train model 
model = LinearRegression()
model.fit(x, y)

# Step 4 : Predict price for new house 
predicted = model.predict([[2000]])
print("Predicted price for 2000 sqft house", predicted[0])




"""
#1  get data 

import pandas as pan
from  sklearn.linear_model import LinearRegression

# the data has to be from smaller to bigger and dont use string 

data1 = {
    "speed": [200, 300, 400, 700, 950],  # feature - what we want the to perform the predictions on]
    "distance": [1120, 1130, 1140, 2300, 2550]  # the out put the ai gives us
}

thedata = pan.DataFrame(data1)


#2 split the data into x(featues) y(label)
X = thedata[["speed"]]  # feature 
Y = thedata["distance"]  # output

#3 train the model 
model  = LinearRegression()
model.fit(X, Y)     # fit is a method 

# 4 predict the distance of the next speed 
predicted = model.predict([[2700]])
print("Predicted distance for the speed", predicted[0])


# installing all the neccesary libraries
import pandas as pd  # data table handling (DataFrame)
from sklearn.model_selection import train_test_split, cross_val_score # splits data into training and testing sets 
from sklearn.linear_model import LinearRegression # model that fits a straight line to a numeric target 
from sklearn.metrics import mean_squared_error, r2_score # evaluate metrics 
# ai can hallucinate as ai cant tell you i dont know so it will just create something for you 
# if their not trained on it hey will say not sure dont have enough data 
# neuronetwork  the brain usesit and so does ai mimick (from how brain process it) 
import matplotlib.pyplot as plt # plotting 



# create a tiny dataset

df = pd.DataFrame({
    "size_sqft": [800, 1200, 1500, 2000, 2500, 3000, 5300],
     "num_bedrooms": [2, 3, 3, 4, 4, 5, 5],
     "age_years": [10, 5, 20, 15, 8, 3, 2],
   "price": [150000, 220000, 260000, 320000, 400000, 480000, 550000]
 })
print("(1) our data (each row = a house)\n", df)