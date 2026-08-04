from src.data.load_data import load_data
import matplotlib.pyplot as plt
import os

BASE_DIR = r"C:\Users\DELL\OneDrive\Desktop\Placement Reduction system\results\images"
os.makedirs(BASE_DIR, exist_ok=True)
def basic_eda(df):
    print("First Five Rows")
    print(df.head())
    print("Last Five Rows")
    print(df.tail())
    print("\n25 to 30 records:")
    print(df.iloc[24:30])
    print("Datatypes")
    print(df.dtypes)
    print("Complete Information")
    print(df.info())
    print("Duplicates")
    print(df.duplicated())
    print("Null Values")
    print(df.isnull().sum())
    print(df["PlacementStatus"].value_counts())
    count = df["PlacementStatus"].value_counts()
    plt.figure(figsize=(5,6))
    plt.bar(count.index,count.values)
    plt.title("Count of Placement Status")
    plt.xlabel("Placement Status")
    plt.ylabel("Count")
    plt.savefig(os.path.join(BASE_DIR, "Placement_Status.png"))
    plt.show()

def univariate_eda(df):
    plt.figure(figsize=(5,6))
    plt.hist(df["CGPA"], bins=10)
    plt.title("Histogram of CGPA")
    plt.xlabel("CGPA")
    plt.ylabel("Frequency")
    plt.savefig(os.path.join(BASE_DIR, "CGPA_Histogram.png"))
    plt.show()
    gendercount = df["Gender"].value_counts()
    plt.figure(figsize=(6, 5))
    plt.pie(gendercount, labels=gendercount.index, autopct="%1.1f%%", startangle=90)
    plt.title("Distribution of Gender")
    plt.xlabel("Gender")
    plt.savefig(os.path.join(BASE_DIR, "Gender_Count.png"))
    plt.show()



if __name__ == "__main__":
    df = load_data()
    basic_eda(df)
    univariate_eda(df)