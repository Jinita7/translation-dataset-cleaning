import pandas as pd 

df=pd.read_excel("test_data.xlsx")
#print(df.head)
print (df.columns)
print (df.isnull().sum())
df=df.dropna()
print (df)
df["English"] =df["English"].str.strip()
df["Latin"]=df["Latin"].str.strip()
df["Manipuri"]=df["Manipuri"].str.strip()
print(df)
df=df[(df["English"]!="") & (df["Latin"]!="") & (df["Manipuri"]!="")]
print(df.duplicated().sum())
df=df.drop_duplicates()
print(df)
print(len(df))
train_data_no=int(len(df)*0.8)
train=df.iloc[:train_data_no]
test=df.iloc[train_data_no:]
print(train)
print(test)
train.to_excel("train.xlsx",index=False)
test.to_excel("test.xlsx",index=False)
     