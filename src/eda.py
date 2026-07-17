import os
import pandas as pd
import matplotlib.pyplot as plt

# Create images folder if it doesn't exist
os.makedirs("images", exist_ok=True)

# Load cleaned dataset
df = pd.read_csv("data/cleaned_players_stats.csv")

# ---------- Top 10 Goal Scorers ----------
top_goals = df.sort_values("Gls", ascending=False).head(10)

plt.figure(figsize=(10, 6))
plt.bar(top_goals["Player"], top_goals["Gls"])
plt.title("Top 10 Goal Scorers")
plt.xlabel("Player")
plt.ylabel("Goals")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("images/top_goal_scorers.png")
plt.close()

# ---------- Top 10 Assist Providers ----------
top_assists = df.sort_values("Ast", ascending=False).head(10)

plt.figure(figsize=(10, 6))
plt.bar(top_assists["Player"], top_assists["Ast"])
plt.title("Top 10 Assist Providers")
plt.xlabel("Player")
plt.ylabel("Assists")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("images/top_assists.png")
plt.close()

# ---------- Goals vs Expected Goals ----------
plt.figure(figsize=(8, 6))
plt.scatter(df["xG"], df["Gls"])
plt.title("Goals vs Expected Goals (xG)")
plt.xlabel("Expected Goals (xG)")
plt.ylabel("Goals Scored")
plt.tight_layout()
plt.savefig("images/goals_vs_xg.png")
plt.close()

print("EDA completed successfully!")
print("Charts saved in the images folder.")