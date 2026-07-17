import pandas as pd

# Load dataset
df = pd.read_csv("data/players_stats.csv")

print("Original Shape:", df.shape)

# Remove duplicate players
df = df.drop_duplicates(subset=["Player", "Squad"])

# Keep only attacking players
attacking_positions = ["FW", "FW,MF", "MF,FW"]

df = df[df["Pos"].isin(attacking_positions)]

# Keep players who played at least 500 minutes
df["Min"] = pd.to_numeric(df["Min"], errors="coerce")
df = df[df["Min"] >= 500]

# Fill missing numerical values with 0
numeric_cols = df.select_dtypes(include="number").columns
df[numeric_cols] = df[numeric_cols].fillna(0)

# Remove rows where Player name is missing
df = df.dropna(subset=["Player"])

print("Cleaned Shape:", df.shape)

# Save cleaned dataset
df.to_csv("data/cleaned_players_stats.csv", index=False)

print("Cleaned dataset saved successfully!")