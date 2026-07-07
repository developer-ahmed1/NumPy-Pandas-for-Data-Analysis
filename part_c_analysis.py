import os
import urllib.request
import pandas as pd

def download_data():
    url = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"
    path = "titanic.csv"
    if not os.path.exists(path):
        print("Downloading Titanic dataset...")
        urllib.request.urlretrieve(url, path)
        print("Download complete.")
    return path

def main():
    csv_path = download_data()
    df = pd.read_csv(csv_path)
    
    print("=== Dataset Shape ===")
    print(df.shape)
    
    print("\n=== Missing Values (Before) ===")
    print(df.isnull().sum())
    
    # Cleaning data
    df['Age'] = df['Age'].fillna(df['Age'].median())
    df['Embarked'] = df['Embarked'].fillna(df['Embarked'].mode()[0])
    df['Cabin'] = df['Cabin'].fillna("Unknown")
    
    print("\n=== Missing Values (After) ===")
    print(df.isnull().sum())
    
    print("\n=== Numerical Statistics ===")
    print(df.describe())
    
    print("\n=== Survival Rate by Gender ===")
    print(df.groupby('Sex')['Survived'].mean())
    
    print("\n=== Survival Rate by Class ===")
    print(df.groupby('Pclass')['Survived'].mean())
    
    print("\n=== Average Fare by Port ===")
    print(df.groupby('Embarked')['Fare'].mean())
    
    # Save the cleaned dataset
    df.to_csv("titanic_cleaned.csv", index=False)
    print("\nCleaned dataset saved to 'titanic_cleaned.csv'")

if __name__ == '__main__':
    main()
