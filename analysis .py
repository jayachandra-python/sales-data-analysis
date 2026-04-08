python
import pandas as pd
data = {
    "Product": ["A", "B", "C"],
    "Sales": [100, 200, 150]
}
df = pd.DataFrame(data)
print(df.describe())
