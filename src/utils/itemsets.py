import pandas as pd
from mlxtend.frequent_patterns import apriori


def frequent_itemsets(df: pd.DataFrame, min_support: float = 0.3) -> pd.DataFrame:
    return apriori(df, min_support=min_support, use_colnames=True)
