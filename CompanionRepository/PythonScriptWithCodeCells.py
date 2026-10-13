# %%
import pandas as pd

# %%
data = [
    ["Mark", 55, "Italy"],
    ["John", 33, "USA"]
]

# %%
df = pd.DataFrame(data, columns=["name", "age", "country"])
df
# %%
