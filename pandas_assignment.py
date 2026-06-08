import pandas as pd #import library
s= pd.read_csv("StudentsPerformance.csv") #load dataset into df
print(s.head(1)) #display first row

s["Total"]=(s["math score"]+s["reading score"]+s["writing score"]) #created new colunm
print(s.head(1))

s["Percentage"]=(s["Total"]/300)*100 #created new colunm
print(s.head(1))

print(f"Top Performer: {s["Percentage"].idxmax()}") #display index no of max percentage
print(f"Bottom Performer: {s["Percentage"].idxmin()}") #display index no of min percentage

print(f"Avg maths: {s["math score"].mean()}") #avg score of maths
print(f"highest maths: {s["math score"].max()}") #max score of maths
print(f"Lowest maths: {s["math score"].min()}")#min score of maths


print(f"Avg Reading: {s["reading score"].mean()}") #avg score of reading sub
print(f"highest reading: {s["reading score"].max()}") #max score of reading sub
print(f"Lowest reading: {s["reading score"].min()}") #min score of reading sub

print(f"Avg Writing: {s["writing score"].mean()}") #avg score of writing sub
print(f"highest writing: {s["writing score"].max()}") #max score of writing sub
print(f"Lowest writing: {s["writing score"].min()}") #min score of writing sub

print("\nTotal Students by Gender:")
print(s["gender"].value_counts())   #total students by gender

print("\nAverage Percentage by Gender:")
print(s.groupby("gender")["Percentage"].mean()) #avg percentage by gender

print("\nHighest Scorer From Each Gender:")
print(s.loc[s.groupby("gender")["Percentage"].idxmax()]) #highest scorer from each gender

top10 = s.sort_values(by="Percentage", ascending=False).head(10) #top 10 students 
print("\nTop 10 Students:")
print(top10)

s.to_csv("StudentsPerformance_Report.csv", index=False) #export into CSV data
print("\nReport Generated Successfully!")
