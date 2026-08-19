import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from db import db
import os
from models import CrimeModel, IucrModel, BeatModel, WardModel, CommunityModel, DistrictModel
def analysis(app):
    os.makedirs("static/plots", exist_ok=True)
    with app.app_context():
        df = pd.read_sql(CrimeModel.query.statement, db.engine)
        #print(df.head())
        #print(df.info())

        print("--- Crime Rate Per Year ---")

        y_crimes = df.groupby("year").size()
        print(y_crimes)
        plt.figure(figsize=(10,5))
        y_crimes.plot(kind="line", marker="*")
        plt.grid(True)
        plt.title("Crimes Rate Over Years")
        plt.xlabel("Year")
        plt.ylabel("Number of crimes")
        plt.savefig("static/plots/crime_rate_over_years.png")
        plt.close()
        #plt.show()

        print("--- Crime category by bar plot ---")

        crimes_count = df["primary_type"].value_counts()
        percentage_of_crimes = (df["primary_type"].value_counts() * 100)
        crime_data = pd.DataFrame({
            "count": crimes_count,
            "percentage": percentage_of_crimes
            })
        print(crime_data)
        print("--- Top Ten Crime Categories ---")
        top_10_crime_categories = crimes_count.head(10)
        print(top_10_crime_categories)
        plt.figure(figsize=(10, 6))
        sns.barplot(x = top_10_crime_categories.values, y = top_10_crime_categories.index)
        plt.title("Top_10_Crime_Categories")
        plt.xlabel("No of Crimes")
        plt.ylabel("Category")
        plt.savefig("static/plots/crime_category.png")
        plt.close()
        #plt.show()

        print("--- Arrest Rate ---")

        arrest_rate = df["arrest"].mean() * 100

        print("Arrest rate:", arrest_rate)

        print(df["arrest"].value_counts())

        #print("####################### Heat map  ##################################")

        #day = ["Monady", "Tuesday", "Wednesday", "Thrusday", "Friday", "Saturday", "Sunday"]
        data = pd.crosstab(df["Day_of_week"],
                           df["Month"]
                           )
        #data = data.reindex(columns=day, fill_value=0)
        #data = data.astype(int)
        plt.figure(figsize=(10, 6))
        sns.heatmap(data, annot=True, fmt ='d', cmap='Blues')
        plt.title("Crime rate By Month and Day of week")
        plt.xlabel("Day of week")
        plt.ylabel("Month")
        plt.savefig("static/plots/arrest_rate.png")
        plt.close()
        #plt.show()


        print("--- Top Ten Community Areas ---")

        output = (
            db.session.query(
                CrimeModel.community_code,
                db.func.count(CrimeModel.id))
            .group_by(CrimeModel.community_code)
            .order_by(db.func.count(CrimeModel.id).desc())
            .limit(10)
            .all())

        community = pd.DataFrame(
            output,
            columns=["community_code", "crime_count"]
        )
        print(community)
        plt.figure(figsize=(10,6))
        sns.barplot(data = community,
                    y = "crime_count",
                    x = "community_code")
        plt.title("Top 10 Communities by No of Crimes")
        plt.ylabel("No of Crimes")
        plt.xlabel("Community Codes")
        plt.savefig("static/plots/community_area.png")
        plt.close()
        #plt.show()

        """
        row = (
            db.session.query(
                CrimeModel.community_name,
                db.func.count(CrimeModel.id).label("crime_count")
                .join(CrimeModel, CrimeModel.community_code == CommunityModel.community_code)
                .group_by(CommunityModel.community_name)
                .order_by(db.func.count(CrimeModel.id).desc()))
                .limit(10)
                .all())

        community_c = pd.DataFrame(
            row,
            columns=["community_name", "crime_count"]
        )
        print(community_c)

        plt.figure(figsize=(10,6))
        sns.barplot(data = community_c,
                    y = "crime_count",
                    x = "community_name")
        plt.title("Top 10 Communities by No of Crimes")
        plt.ylabel("No of Crimes")
        plt.xlabel("Community Codes")
        plt.show()
        """

        
         

        




