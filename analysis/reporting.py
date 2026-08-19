from db import db
from sqlalchemy import text
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def reporting(app):
    with app.app_context():
        #print("---------------------Table creation ------------")
        db.session.execute(text(""" CREATE TABLE IF NOT EXISTS crime_yearly(year INTEGER, crime_count INTEGER)"""))
        db.session.commit()

        db.session.execute(text(""" CREATE TABLE IF NOT EXISTS crime_category(primary_type Text, crime_count INTEGER, percentage REAL )"""))
        db.session.commit()

        db.session.execute(text(""" CREATE TABLE IF NOT EXISTS arrest_yearly(year INTEGER, arrest_count INTEGER )"""))
        db.session.commit()


        
        #print("---------------------data insertion ------------")

        db.session.execute(text(""" DELETE FROM crime_yearly """))
        db.session.execute(text(""" INSERT INTO crime_yearly(year, crime_count)
                                    SELECT year, COUNT(*) AS crime_count
                                    FROM chicago_crime_data
                                    GROUP BY year
                                    ORDER BY year """))
        db.session.commit()

        db.session.execute(text(""" DELETE FROM crime_category """))
        db.session.execute(text(""" INSERT INTO crime_category(primary_type, crime_count, percentage)
                                    SELECT primary_type, COUNT(*) AS crime_count,
                                    ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM chicago_crime_data), 2) AS percentage
                                    FROM chicago_crime_data
                                    WHERE primary_type is not null
                                    GROUP BY primary_type
                                    ORDER BY crime_count desc """))
        db.session.commit()

        db.session.execute(text(""" DELETE FROM arrest_yearly """))
        db.session.execute(text(""" INSERT INTO arrest_yearly(year, arrest_count)
                                    SELECT year, SUM(arrest)
                                    FROM chicago_crime_data
                                    GROUP BY year
                                    ORDER BY year """))
        
        db.session.commit()
        print("--- Yearly Crime Rate ---")

        
        output = db.session.execute(text("""SELECT * FROM crime_yearly
                                            ORDER BY year """))
        rows = output.fetchall()
        for row in rows:
            print(row)

        print("--- Crime Catagory ---")

        output = db.session.execute(text("""SELECT * FROM crime_category """))
        rows = output.fetchall()
        for row in rows:
            print(row)
        print("--- Yearly Arrest Rate ---")
        output = db.session.execute(text("""SELECT * FROM arrest_yearly """))
        rows = output.fetchall()
        for row in rows:
            print(row)


        #print("------------------########### views creation ###########-----------------")



        db.session.execute(text(""" CREATE VIEW IF NOT EXISTS view__crime_yearly AS
                                    select year, crime_count from crime_yearly
                                    order by year"""))
        db.session.commit()
        print("View created sucessfully")


        db.session.execute(text(""" CREATE VIEW IF NOT EXISTS view__crime_category AS
                                    select primary_type, crime_count, percentage from crime_category
                                    order by crime_count desc"""))
        db.session.commit()
        print("View created sucessfully")


        db.session.execute(text(""" CREATE VIEW IF NOT EXISTS view__arrest_yearly AS
                                    select year, arrest_count from arrest_yearly
                                    order by year """))
        db.session.commit()
        print("View created sucessfully")
        
        print("--------------------- Output view  ------------")

        output = db.session.execute(text("""SELECT * FROM view__crime_yearly """))
        rows = output.fetchall()
        for row in rows:
            print(row)
        

        output = db.session.execute(text("""SELECT * FROM view__crime_category limit 10 """))
        rows = output.fetchall()
        for row in rows:
            print(row)

        output = db.session.execute(text("""SELECT * FROM view__arrest_yearly """))
        rows = output.fetchall()
        for row in rows:
            print(row)

    with app.app_context():
        df_cy = pd.read_sql(text("select * from view__crime_yearly"), db.engine)
        df_cc = pd.read_sql(text("select * from view__crime_category"), db.engine)
        df_a = pd.read_sql(text("select * from view__arrest_yearly"), db.engine)
        print("---------------------------------")
        print(df_cy)
        print("---------------------------------")
        print(df_cc)
        print("---------------------------------")
        print(df_a)
        print("---------------------------------")
        df_cc = df_cc.head(10)
        print("---------------------------------")
        print(df_cc)
        #print("----------------- plots --------------------")
        plt.figure(figsize=(10,6))
        sns.lineplot(data = df_cy,
                     x = "year",
                     y = "crime_count",
                     marker = "o")
        plt.title("Crime count by year")
        plt.xlabel("Year")
        plt.ylabel("No of Crimes")
        plt.savefig("static/plots/crime_count_view.png")
        plt.close()
        #plt.show()


        plt.figure(figsize=(10,6))
        sns.barplot(data = df_cc,
                     x = "crime_count",
                     y = "primary_type")
        plt.title("Top 10 Crime Categories")
        plt.xlabel("No of Crimes")
        plt.ylabel("Crime Type")
        plt.tight_layout()
        plt.savefig("static/plots/Top_10_crimes_view.png")
        plt.close()
        #plt.show()

        plt.figure(figsize=(10,6))
        sns.barplot(data = df_cc,
                     x = "percentage",
                     y = "primary_type")
        plt.title("Top 10 Crime Categories by Percentage")
        plt.xlabel("Percentage of Toatl Crimes")
        plt.ylabel("Crime Type")
        plt.tight_layout()
        plt.savefig("static/plots/crime_percentage.png")
        plt.close()
        #plt.show()







