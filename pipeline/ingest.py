import pandas as pd

#def load_crime():
#    crime = pd.read_csv(r"C:\Users\naresh\OneDrive\Documents\Desktop\Chicago_Crime_Project\data\chicago_crime_dataset.csv")
    
#    return (crime)


def load_the_datasets():
    crime = pd.read_csv(r"C:\Users\naresh\OneDrive\Documents\Desktop\Chicago_Crime_Project\data\chicago_crime_dataset.csv")
    district = pd.read_csv(r"C:\Users\naresh\OneDrive\Documents\Desktop\Chicago_Crime_Project\data\chicago_district_ps_info.csv")
    community = pd.read_csv(r"C:\Users\naresh\OneDrive\Documents\Desktop\Chicago_Crime_Project\data\chicago_city_community.csv")
    ward = pd.read_csv(r"C:\Users\naresh\OneDrive\Documents\Desktop\Chicago_Crime_Project\data\chicago_ward_offices.csv")
    police_beat = pd.read_csv(r"C:\Users\naresh\OneDrive\Documents\Desktop\Chicago_Crime_Project\data\chicago_police_beat_info.csv")
    iucr = pd.read_csv(r"C:\Users\naresh\OneDrive\Documents\Desktop\Chicago_Crime_Project\data\iucr_codes.csv")

    return (crime, district, community, ward, police_beat, iucr)


if __name__ == "__main__":
    data = load_the_datasets()

    for df in data:
        #print(df.head(10))
        print("##########################")
        print(df.info())
        print("##########################")
        #print(df.shape)
        #print("##########################")
        # print(df.dtypes)
    


