import pandas as pd
from ai_engine import get_ai_insights

# 🔥 Sample data create karo
data = {
    "Product": ["A", "B", "C", "A", "B"],
    "Sales": [100, 200, 150, 120, 180]
}

df = pd.DataFrame(data)

# 🔥 AI function call
result = get_ai_insights(df)

print(result)