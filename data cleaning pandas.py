import pandas as pd
df = pd.read_csv(r"C:\Users\Administrator\Downloads\PandasYouTubeSeries-main\PandasYouTubeSeries-main\Customer Call List.csv")

pd.set_option("display.max_columns", None)
pd.set_option("display.max_rows", None)

df.drop_duplicates(inplace= True)

df.drop(["Not_Useful_Column","Unnamed: 8","Unnamed: 9"], axis="columns", inplace= True)
 
df["Last_Name"] = df["Last_Name"].str.strip("/..._")

df= df.replace("N/a", "")
df= df.fillna("")
 
df["Phone_Number"]= df["Phone_Number"].apply(lambda x: str(x))
df["Phone_Number"]= df["Phone_Number"].str.replace("[^0-9]","",regex= True)
df["Phone_Number"]= df["Phone_Number"].apply(lambda x: x[0:3]+"-"+x[3:6]+"-"+x[6:])
df["Phone_Number"]= df["Phone_Number"].str.replace("--","")

df[["Street","State","Zip Code"]]= df["Address"].str.split(",",n=2,expand=True)
df= df.fillna("")
df[["Paying Customer","Do_Not_Contact"]]= df[["Paying Customer","Do_Not_Contact"]].replace("Yes","Y")
df[["Paying Customer","Do_Not_Contact"]]= df[["Paying Customer","Do_Not_Contact"]].replace("No","N")

for x in df.index:
   if df.loc[x,"Do_Not_Contact"]=="Y":
    df.drop(x,inplace= True)

for x in df.index:
  if df.loc[x,"Phone_Number"]=="":
    df.drop(x,inplace=True)

df= df.reset_index(drop=True)

print(df)
