import pandas as pd


def find_products(products: pd.DataFrame) -> pd.DataFrame:
    df = products[(products['low_fats '] == 'Y') &
                  (products['recyclable'] == 'Y')]
    df = df[['product_id']]
    return df


data = {'product_id': [0, 1, 2, 3, 4], 'low_fats ': [
    'Y', 'Y', 'N', 'Y', 'N'], 'recyclable': ['N', 'Y', 'Y', 'Y', 'N']}
products_df = pd.DataFrame(data)
Result = find_products(products_df)
print(f"Recyclable and Low Fat Products is {Result}")
