import pandas as pd
import re


def load_data(file_path):
    try:
        return pd.read_csv(file_path)
    except FileNotFoundError:
        return None


def explore_data(df):
    print(df.shape)
    print(df.columns.tolist())
    df.info()
    print(df.describe())


def clean_data(df):
    df['Age'] = df['Age'].fillna(df['Age'].median())
    df = df.drop(columns=['Cabin'])
    return df


def create_features(df):
    df['FamilySize'] = df['SibSp'] + df['Parch'] + 1
    bins = [0, 12, 18, 60, 100]
    labels = ['Child', 'Teenager', 'Adult', 'Senior']
    df['AgeGroup'] = pd.cut(df['Age'], bins=bins, labels=labels)
    df['Title'] = df['Name'].str.extract(r' ([A-Za-z]+)\.', expand=False)
    return df


def analyze_data(df):
    rich_women = df.loc[(df['Sex'] == 'female') & (
        df['Age'] >= 30) & (df['Pclass'] == 1)]
    print(len(rich_women))
    print(df.groupby('Sex')['Survived'].mean())
    print(df.groupby('Pclass')['Fare'].mean())
    print(df.sort_values('Fare', ascending=False)[['Name', 'Fare']].head(5))
    survivors = df[df['Survived'] == 1]
    print(survivors.sort_values('Age').head(1))
    print(survivors.sort_values('Age', ascending=False).head(1))
    print(df.corr(numeric_only=True))


if __name__ == "__main__":
    titanic_df = load_data(
        'C:\\Users\\ram\\Desktop\\IEEE\\Tasks\\week_3\\tested.csv')

    if titanic_df is not None:
        explore_data(titanic_df)
        titanic_df = clean_data(titanic_df)
        titanic_df = create_features(titanic_df)
        analyze_data(titanic_df)
        titanic_df.to_csv('ModifiedTitanic.csv', index=False)
