import pandas as pd


def read_big_table() -> pd.DataFrame:
    return pd.read_parquet("resources/big.parquet")


def print_table_info(df: pd.DataFrame):
    print(df.info())


def print_table_sample(df: pd.DataFrame):
    print(df.head())
    print(df.tail())
    # return df[["Date", "Value", "ProductId", "StoreId"]]


def get_sales_table(df: pd.DataFrame) -> pd.DataFrame:
    return df[["Date", "Value", "ProductId", "StoreId"]].copy()


def get_products_table(df: pd.DataFrame) -> pd.DataFrame:
    return (
        df[["ProductId", "ProductName", "Category", "Subcategory"]]
        .drop_duplicates()
        .copy()
    )


def get_stores_table(df: pd.DataFrame) -> pd.DataFrame:
    return (
        df[["StoreId", "StoreName", "State", "Street", "Country"]]
        .drop_duplicates()
        .copy()
    )


def create_new_tables_parquet_with_pandas(source: pd.DataFrame):
    get_sales_table(source).to_parquet("resources/fact_sales_pandas.parquet")
    get_products_table(source).to_parquet("resources/dim_products_pandas.parquet")
    get_stores_table(source).to_parquet("resources/dim_stores_pandas.parquet")


def get_sales_by_store(df: pd.DataFrame) -> pd.DataFrame:
    # return big_table_pandas.groupby(['StoreId', 'StoreName'])['Value'].sum()
    return (
        df.groupby(["StoreId", "StoreName"])
        .aggregate({"Value": "sum"})
        .rename(columns={"Value": "TotalSales"})
    )


def get_sales_by_product(df: pd.DataFrame) -> pd.DataFrame:
    return (
        df[["ProductId", "ProductName", "Category", "Subcategory", "Value"]]
        .groupby(["ProductId", "ProductName", "Category", "Subcategory"])
        .aggregate({"Value": "sum"})
    )


def get_share_by_store(df: pd.DataFrame) -> pd.DataFrame:
    return (
        df[["StoreId", "StoreName", "Value"]]
        .groupby(["StoreId", "StoreName"])
        .aggregate({"Value": "sum"})
        .assign(
            TotalSales=lambda x: x["Value"].sum(),
            StoreShare=lambda y: y["Value"] / y["TotalSales"] * 100,
        )
    )


if __name__ == "__main__":
    big = read_big_table()

    print_table_info(big)
    print_table_sample(big)

    create_new_tables_parquet_with_pandas(big)

    print(pd.read_parquet("resources/fact_sales_pandas.parquet"))
    print(pd.read_parquet("resources/dim_products_pandas.parquet"))
    print(pd.read_parquet("resources/dim_stores_pandas.parquet"))

    print(get_sales_by_product(big))
    print(get_sales_by_store(big))
    print(get_share_by_store(big))
