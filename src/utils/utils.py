from pathlib import Path
from typing import Optional

import pandas as pd


def generalist_dataset(csv_file: Path, column_drop: Optional[str]) -> pd.DataFrame:
  df = pd.read_csv(csv_file)
  pd.set_option('display.max_columns', None)
  return df.drop(columns=column_drop)

def angry_panda(content):
  pd.set_option('display.max_columns', None)
  pd.set_option('display.width', None)
  pd.set_option('display.max_colwidth', None)
  print(content)

def insights(rules_filtered):
    for _, row in rules_filtered.iterrows():
        antecedente = ", ".join(list(row["antecedents"]))
        consequente = ", ".join(list(row["consequents"]))
        print(
            f"Clientes que compram [{antecedente}] "
            f"tendem a comprar [{consequente}] "
            f"(confiança={row['confidence']:.2f}, lift={row['lift']:.2f})"
        )