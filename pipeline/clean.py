import pandas as pd
import numpy as np
from .ingest import load_the_datasets

crime, district, community, ward, police_beat, iucr = load_the_datasets()
def crime_data_clean():
    
    df = crime.copy()
    print("-----date to datetime -------")
    df["date"] = pd.to_datetime(df["date"])
    df["date_of_update"] = pd.to_datetime(df["date_of_update"])
    print(df.info())
    print("##########################################")
    print(df.isnull().sum())
    print("##########################################")
    print("-----handling null values -------")
    df["location_desc"] = df["location_desc"].fillna("others")
    df["ward_no"] = pd.to_numeric(df["ward_no"]).astype("Int64")
    df["iucr_code"] = pd.to_numeric(df["iucr_code"]).astype("Int64")
    df["community_code"] = pd.to_numeric(df["community_code"]).astype("Int64")
    print("##########################################")
    print(df.isnull().sum())
    print("##########################################")
    #df["iucr_code"] = (df["iucr_code"].astype("string").str.strip())
    df = df.dropna(subset = ["latitude", "longitude", "x_coordinate", "y_coordinate", "location"])

    print("-----categorial fields -------")
    c_columns = ["block","primary_type", "description", "location_desc"]
    for col in c_columns:
        df[col] = df[col].astype("string").str.strip().str.upper()
        
    print("##########################################")
    print(df.info())
    print("##########################################")
    
    print("-------New features ---------")
    df["Month"] = df["date"].dt.month
    df["Day_of_week"] = df["date"].dt.day_name()
    df["Hour"] = df["date"].dt.hour

    #df["date"] = pd.to_datetime(df["date"]).dt.to_pydatetime()
    #df["date_of_update"] = pd.to_datetime(df["date_of_update"]).dt.to_pydatetime()
    #df["date_of_update"] = df["date_of_update"].apply(lambda x: x.to_pydatetime() if pd.notna(x) else None)
    print("##########################################")
    print(df.info())
    print("##########################################")
    print("-------Missing value percentage ---------")

    missing_values_percentage = (df.isnull().sum() / len(df)) * 100
    print(missing_values_percentage)
    columns_d = missing_values_percentage[missing_values_percentage > 50].index
    print(columns_d)
    return df
df = crime_data_clean()


print("####################################################")

def community_clean():
    
    df_c = community.copy()
    print("##########################################")
    print(df_c.info())
    df_c["community_code"] = pd.to_numeric(df_c["community_code"]).astype("Int64")
    print("##########################################")
    print(df_c.isnull().sum())
    print("##########################################")
    return df_c
df_c = community_clean()

print("####################################################")

def ward_clean():
    
    df_w = ward.copy()
    print("####################################################")
    print(df_w.info())
    print("##########################################")
    print(df_w.isnull().sum())
    return df_w
df_w = ward_clean()



def police_beat_clean():
    
    df_p = police_beat.copy()
    print("####################################################")
    print(df_p.info())
    print("##########################################")
    print(df_p.isnull().sum())
    return df_p
df_p = police_beat_clean()


def iucr_clean():
    
    df_i = iucr.copy()
    print("####################################################")
    print(df_i.info())
    print("##########################################")
    print(df_i.isnull().sum())
    #df_i["iucr_code"] = (df_i["iucr_code"].astype("string").str.strip())
    return df_i
df_i = iucr_clean()


def district_clean():
    
    df_d = district.copy()
    print("####################################################")
    print(df_d.info())
    print("##########################################")
    print(df_d.isnull().sum())
    return df_d
df_d = district_clean()








