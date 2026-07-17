import os
import pandas as pd
import matplotlib.pyplot as plt

# Ensure images folder exists
os.makedirs("images", exist_ok=True)

# Load rankings
df = pd.read_csv("data/player_rankings.csv")

# Top 10 players
top10 = df.head(10)

plt.figure(figsize=(12, 6))
plt.bar(top10["Player"], top10["Fraud_Index"])
plt.title("Top 10 Players by Fraud Index")
plt.xlabel("Player")
plt.ylabel("Fraud Index")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()

plt.savefig("images/fraud_index_ranking.png")
plt.close()

print("Final visualization created successfully!")