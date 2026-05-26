import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("penguins.csv")
df = df.dropna(subset=["bill_length_mm", "bill_depth_mm", "species"])

for species, group in df.groupby("species"):
    plt.scatter(
        group["bill_length_mm"],
        group["bill_depth_mm"],
        label=species,
        alpha=0.7,
    )

plt.xlabel("Bill length (mm)")
plt.ylabel("Bill depth (mm)")
plt.title("Palmer Penguins")
plt.legend()
plt.tight_layout()
plt.savefig("penguins.png", dpi=150)
