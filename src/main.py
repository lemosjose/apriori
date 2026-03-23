#Gerado por IA, somente colando as funções dos outros arquivos
# DataSet propositalmente não incluso, para servir com datasets 
#diferentes
from __future__ import annotations

import sys
import warnings
from pathlib import Path

warnings.filterwarnings("ignore", category=DeprecationWarning)

_SRC = Path(__file__).resolve().parent
if str(_SRC) not in sys.path:
    sys.path.insert(0, str(_SRC))

from utils.itemsets import frequent_itemsets
from utils.rules import association_rules, filtered_rules
from utils.utils import angry_panda, generalist_dataset, insights


def main() -> None:
    project_root = _SRC.parent
    csv_path = project_root / "dataset.csv"

    df = generalist_dataset(csv_path, "transacao")

    itemsets = frequent_itemsets(df, min_support=0.3)
    print("Itemsets comuns")
    print(itemsets.sort_values(by="support", ascending=False))

    rules = association_rules(itemsets, metric="confidence", min_threshold=0.6)
    print("Associações:")
    angry_panda(rules)

    rules_filtered = filtered_rules(rules, min_lift=1, min_confidence=0.6)
    print("Regras relevantes")
    print(
        rules_filtered[
            ["antecedents", "consequents", "support", "confidence", "lift"]
        ]
    )

    insights(rules_filtered)


if __name__ == "__main__":
    main()
