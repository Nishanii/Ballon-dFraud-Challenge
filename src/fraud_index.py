import pandas as pd

# Load cleaned dataset
df = pd.read_csv("data/cleaned_players_stats.csv")

# Avoid division by zero
df = df[df["90s"] > 0]

# Feature Engineering
df["Goals_per90"] = df["Gls"] / df["90s"]
df["Assists_per90"] = df["Ast"] / df["90s"]
df["xG_per90"] = df["xG"] / df["90s"]
df["xA_per90"] = df["xA"] / df["90s"]

# Shot Accuracy
df["Shot_Accuracy"] = (df["SoT"] / df["Sh"]).fillna(0)

# Fraud Score
df["Fraud_Index"] = (
    0.35 * df["Goals_per90"] +
    0.25 * df["Assists_per90"] +
    0.20 * df["xG_per90"] +
    0.10 * df["xA_per90"] +
    0.10 * df["Shot_Accuracy"]
)

# Scale to 100
max_score = df["Fraud_Index"].max()
df["Fraud_Index"] = (df["Fraud_Index"] / max_score) * 100

# Rank players
ranking = df.sort_values("Fraud_Index", ascending=False)

# Keep Top 10
top10 = ranking[[
    "Player",
    "Squad",
    "Gls",
    "Ast",
    "Fraud_Index"
]].head(10)

print("\nTop 10 Players\n")
print(top10)

# Save results
ranking.to_csv("data/player_rankings.csv", index=False)

print("\nRankings saved successfully!")