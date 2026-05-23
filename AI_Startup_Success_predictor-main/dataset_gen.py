import pandas as pd
import numpy as np

n = 200
data = {
    "status": np.random.choice(["acquired", "closed", "ipo", "operating"], n),
    "country_code": np.random.choice(["USA", "GBR", "IND", "CAN", "FRA", "DEU", "CHN", "ISR"], n),
    "category_list": np.random.choice(["Software|SaaS", "Biotechnology|Health", "E-Commerce|Retail", "Clean Technology|Energy", "Mobile|Apps"], n),
    "funding_rounds": np.random.randint(1, 10, n),
    "funding_total_usd": np.random.randint(100000, 100000000, n),
    "founded_at": [f"{np.random.randint(2010, 2024)}-01-01" for _ in range(n)]
}

df = pd.DataFrame(data)
df.to_csv("dataset.csv", index=False)
print("Mock dataset.csv created.")