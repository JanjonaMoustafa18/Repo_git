import pandas as pd


def find_customers(customers: pd.DataFrame, orders: pd.DataFrame) -> pd.DataFrame:
    df = customers[~customers['id'].isin(orders['customer_id'])]
    df = df[['name']]
    df = df.rename(columns={'name': 'Customers'})
    return df


# Example usage:
data_customers = {'id': [1, 2, 3, 4], 'name': ['Joe', 'Henry', 'Sam', 'Max']}
customers_df = pd.DataFrame(data_customers)
data_orders = {'id': [1, 2], 'customer_id': [3, 1]}
orders_df = pd.DataFrame(data_orders)
Result = find_customers(customers_df, orders_df)
print(f"Customers who never order: {Result}")
