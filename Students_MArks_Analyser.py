#STUDENT_MARKS_ANALYZER PROJECT

import pandas as pd
import numpy as np

#Load Dataset
df = pd.read_csv("students_with_missing_values.csv")

#Calculate Total Marks Subject wise
df["Total"] = df[["Math","Science","English"]].sum(axis = 1)  

#Calculate Average Marks
df["Average"] = df["Total"]/3

#Assigning Grades
conditions = [
    df["Average"] >= 90,
    df["Average"] >= 75,
    df["Average"] >= 60,
    df["Average"] >= 40
]
grades = ['A','B','C','D']

df["Grade"] = np.select(conditions,grades,default = 'F')

#Find topper
topper = df.loc[df["Total"].idxmax()]

#Subject wise Average
subject_avg = df[["Math","Science","English"]].mean()

#Pass Percentage (PASS if score is >=40 in all subjects)
df["Pass"] = (df[["Math","Science","English"]] >= 40).all(axis = 1)
pass_percentage = df["Pass"].mean() * 100

print("Topper of the class is: \n",topper)
print("\n")
print("Subject-wise Average: \n",subject_avg)
print("\n")
print("\n Pass Percentage of the class is: \n",pass_percentage)
print("\n")

#Displaying the top 10 students List
toppers_list = df.sort_values(by = ["Average"],ascending = False,inplace = False,ignore_index = True).head(10)
print("The TOP 10 students in the class are: \n",toppers_list)
print("\n")

#Calculating TOP 5 students got high score in MATH subject
math_topper_list = df.sort_values(by = ["Math"],ascending = False,inplace = False,ignore_index = True).head(5)
print("Top 5 Math Toppers List is: \n",math_topper_list)