from math import nan
from pickle import TRUE
from token import SLASH
import pandas as pd


#files opening in pandas
# file_data = pd.read_csv(r"C:\Users\Hassan TRJ\Downloads\sales_data_sample.csv", encoding="latin1")
# print(file_data)

# file_excel=pd.read_excel(r"C:\Users\Hassan TRJ\Downloads\SampleSuperstore.xlsx",engine="xlrd")
# print(file_excel)

# json_data=pd.read_json(r"C:\Users\Hassan TRJ\Downloads\sample_Data.json")
# print(json_data)

#saving data into files 
# dic={
#     "Name" :["hassan","haziq","Ahmad","Mujaddad","Umair","Ehsanullah"],
#     "Age" :[23,24,22,22,23,22],
#     "Roll no" :[1,2,3,4,5,6],
#     "Class":["SE","SE","SE","SE","SE","SE"]
#     }

# dataframe=pd.DataFrame(dic)
# dataframe.to_excel("UniversityExcel.xlsx",index=False)
# print(dataframe)

#data understanding
#head will give us by default first 5 rows and tail will give last 5 default rows
# data=pd.read_csv(r"C:\Users\Hassan TRJ\Downloads\sales_data_sample.csv",encoding="latin1")
# print(data.head(10))
# print("Last 10 rows")
# data=pd.read_csv(r"C:\Users\Hassan TRJ\Downloads\sales_data_sample.csv",encoding="latin1")
# print(data.tail(10))
# print(data.info())

# print("the infromation about the data set is ")
# print(dataframe.info())
# print("The descriptive statistics is as follows ")
# # print(dataframe.describe())
# print(f'Shape of dataset :{dataframe.shape}')
# print(f'columns of dataset :{dataframe.columns}')
#selecting col
# single_col=df[['Name','Salary']]
# print(single_col)


#filtering 
#selecting rows on certain conditions and only selected cols as well
# selected=df[(df['Salary']>40000)&(df['Blood_Group']=='A+')][['Name',"Salary"]]
# print(selected)


#ADVANCED PANDAS******************************************************************************************

#CRUD Operaions
# df.insert(0,'Index',[1,2,3,4,5,6,7,8,9])
# print(df)
# df.loc[0,'Salary']=2000000
# print(df)
# df['Roll_Number']=df['Roll_Number']*5.5
# print(df)
# df.drop(columns=['Index'],inplace=True)
# print("Modified data")
# print(df)
#detecting missing values and handling
# print(df)
# print(df.isnull())
# print(df.dropna(inplace=True))
# print(df)
# print(df)
# df.fillna({'Salary':df['Salary'].mean()},inplace=True) #it is doing like a maps that will fill the salary col nan values with mean of the column
# print(df)
# df.dropna(inplace=True)
# print(df)
#interpolation & sorting
# df['Salary']=df['Salary'].interpolate(method='linear')
# print(df)
# print(df)
# df.sort_values(by=['Roll_Number','Salary'],ascending=[False,True],inplace=True)
# print(df)
# dictinary ={
#    "Name":["Hassan",nan,"ALi","raza","Haziq","Mujaddad","Umair","Ehsan","Ahmad"],
#    "Roll_Number":[21,nan,23,24,9,24,3,32,27],
#    "Class":['se','se','cs','cs','se','it','it','se','it'],
#    "Blood_Group" :['A+',None,'B+','O+','A+','O-','O+','AB+','B+'],
#    "Salary":[9,8,7,6,5,0,7,5,3]
# }

# df=pd.DataFrame(dictinary)
#aggregation -> mean , mode, median, std , sum ,average
# print(f"Sum of Salary :{df['Salary'].sum()}")
# print(f"Median of Salary :{df['Salary'].mean()}")
# print(f"Standard Deviation of Salary :{df['Salary'].std()}")
# print(f"MAx of Salary :{df['Salary'].max()}")
# print(f"Min of Salary :{df['Salary'].min()}")
# print(f"Average of Salary :{df['Salary'].sum()/df['Salary'].size}")

#grouped=df.groupby(['Class','Name','Roll_Number'])['Salary'].first() 
#The most important thing that i have notices is that their is 
#not any kind of work of aggregation functio but to return the data it self we uses it bcz the group 
#by function return only object
#print(grouped)

dic1={
    'Id':[1,2,3,4,5,6],
    'Name':['hassan','Ali','haziq','babar','ahmad','ilyas'],
    'Age':[22,21,21,23,21,24]
    }

dic2={
    'Id':[1,2,3,4,5,7],
    'Order':['laptop','mouse','keyboard','screen','camera','light'],
    'Amount':[1000,1002,1003,1005,1007,1008]
    }

df1=pd.DataFrame(dic1)
df2=pd.DataFrame(dic2)
# print('Inner join')
# df3=pd.merge(df1,df2,on='Id',how='inner')
# print(df3)
# print('outer join')
# df3=pd.merge(df1,df2,on='Id',how='outer')
# print(df3)
# print('left join')
# df3=pd.merge(df1,df2,on='Id',how='left')
# print(df3)
# print('right join')
# df3=pd.merge(df1,df2,on='Id',how='right')
# print(df3)

# df3=pd.concat([df1,df2],axis=0,ignore_index=True)
# print(df3)







