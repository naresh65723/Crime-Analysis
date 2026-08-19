import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from db import db

from models import CrimeModel, IucrModel, BeatModel, WardModel, CommunityModel, DistrictModel
def pattern(app):

    with app.app_context():
        df = pd.read_sql(CrimeModel.query.statement, db.engine)
        #print(df.head(5))
        #print(df.info())
        print("--- Crimes By Hours ---")
        crimes_by_h = df.groupby("Hour").size()
        print(crimes_by_h)

        plt.figure(figsize=(10,6))
        plt.plot(crimes_by_h.index,
                 crimes_by_h.values, marker="*")
        plt.xlabel("Hours")
        plt.ylabel("No of crimes")
        plt.title("Crime intensity by Time")
        plt.xticks(range(25))
        plt.grid(True)
        plt.savefig("static/plots/crime_rate_by_hours.png")
        plt.close()
        #plt.show()

        print("--- Crime Counts By Community Areas ---")

        c_counts = df.groupby("community_code").size().dropna()
        print(c_counts)
        mean = np.mean(c_counts.values)
        print("Mean:", mean)
        median = np.median(c_counts.values)
        print("Median:", median)
        std = np.std(c_counts.values)
        print("Std:", std)
        print("-----------------------")

        plt.figure(figsize=(10,6))
        plt.boxplot(c_counts.values)
        plt.ylabel("Crime Count")
        plt.title("Crime Counts by Community Area")
        plt.savefig("static/plots/crime_count_by_area.png")
        plt.close()
        #plt.show()
        print("--- IQR Methods ---")
        Q1 = np.percentile(c_counts.values, 25)
        Q3 = np.percentile(c_counts.values, 75)

        IQR = Q3 - Q1

        l_limit = Q1 - 1.5 * IQR
        u_limit = Q3 + 1.5 * IQR

        outliers = c_counts[(c_counts < l_limit) | (c_counts > u_limit)]
        print("Outliers:", outliers)

        print("Q1:", Q1)
        print("Q3:", Q3)
        print("IQR:", IQR)
        print("LOWER LIMIT:", l_limit)
        print("UPPER LIMIT:", u_limit)

        print("--- Correlation Matrix ---")
        df["Arrest_num"] = (df["arrest"].astype(str).str.upper().map({"TRUE": 1, "FALSE": 0}))

        df_corr = df[["year", "Month", "Hour", "Arrest_num", "community_code"]].copy()

        corr_matrix = df_corr.corr()
        print("Correlation matrix:" , corr_matrix)

        plt.figure(figsize=(10,6))
        sns.heatmap(corr_matrix, annot = True, cmap ="coolwarm", fmt=".2f")
        plt.title("Crime Data Correlation Matrix")
        plt.savefig("static/plots/correlation_matrix.png")
        plt.close()
        #plt.show()








