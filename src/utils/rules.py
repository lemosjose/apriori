import pandas as pd
from mlxtend.frequent_patterns import association_rules as mlx_association_rules

def association_rules(
    frequent_itemsets: pd.DataFrame,
    min_threshold: float = 0.6,
    metric: str = "confidence",
) -> pd.DataFrame:
    return mlx_association_rules(
        frequent_itemsets,
        metric=metric,
        min_threshold=min_threshold,
    )


def filtered_rules(
    rules: pd.DataFrame,
    min_lift: float = 1,
    min_confidence: float = 0.6,
) -> pd.DataFrame:
    return rules[
        (rules["lift"] > min_lift) & (rules["confidence"] >= min_confidence)
    ].sort_values(by="lift", ascending=False)
