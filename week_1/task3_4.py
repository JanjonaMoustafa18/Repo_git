import pandas as pd


def article_views(views: pd.DataFrame) -> pd.DataFrame:
    df = views[views['author_id'] == views['viewer_id']]
    df = df[['author_id']]
    df = df.rename(columns={'author_id': 'id'})
    df = df.drop_duplicates()
    df = df.sort_values(by='id')
    return df


data = {'article_id': [1, 1, 2, 2, 4, 3, 3], 'author_id': [3, 3, 7, 7, 7, 4, 4], 'viewer_id': [
    5, 6, 7, 6, 1, 4, 4], 'view_date': ['2019-08-01']*7}
views = pd.DataFrame(data)
Result = article_views(views)
print(f"Article Views is {Result}")
