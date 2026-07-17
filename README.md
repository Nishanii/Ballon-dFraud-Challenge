# ⚽ Ballon d'Or or Ballon d'Fraud Challenge

## Project Overview

This project analyzes attacking football players using publicly available statistics and introduces a custom **Fraud Index** to evaluate whether a player's reputation is supported by on-field performance.

The project includes data cleaning, exploratory data analysis (EDA), feature engineering, visualization, and player ranking using a custom scoring methodology.

---

## Dataset Source

Dataset: FBref / European Football Player Statistics (2024–2025)

The dataset contains player statistics including:

- Goals
- Assists
- Minutes Played
- Expected Goals (xG)
- Expected Assists (xA)
- Shots
- Shots on Target
- Playing Position
- Team

---

## Data Cleaning Process

The following preprocessing steps were performed:

- Removed duplicate player entries
- Filtered only attacking players (Forwards and Forward/Midfielders)
- Removed players with fewer than 500 minutes played
- Filled missing numerical values with 0
- Saved the cleaned dataset for further analysis

---

## Feature Engineering

The following features were created:

- Goals per 90
- Assists per 90
- xG per 90
- xA per 90
- Shot Accuracy

---

## Fraud Index Formula

Fraud Index =
0.35 × Goals per 90 +
0.25 × Assists per 90 +
0.20 × xG per 90 +
0.10 × xA per 90 +
0.10 × Shot Accuracy

The score is normalized to a scale of 0–100.

Higher Fraud Index values indicate stronger attacking performance according to this methodology.

---

## Methodology

1. Load dataset
2. Clean data
3. Filter attacking players
4. Engineer new features
5. Compute Fraud Index
6. Rank players
7. Generate visualizations
8. Summarize findings

---

## Visualizations

The project includes:

- Top Goal Scorers
- Top Assist Providers
- Goals vs xG
- Top 10 Players by Fraud Index

All charts are available in the **images/** folder.

---

## Final Player Rankings

See:

`data/player_rankings.csv`

---

## Key Insights

- Goals alone are not enough to evaluate attacking performance.
- Expected Goals (xG) and Expected Assists (xA) provide additional context.
- Players with balanced scoring and creativity generally achieve higher Fraud Index values.
- The Fraud Index combines multiple attacking metrics rather than relying on a single statistic.

---

## Technologies Used

- Python
- Pandas
- Matplotlib
- NumPy

---

## Repository Structure

```
Ballon-dFraud-Challenge
│
├── data
├── images
├── notebooks
├── src
├── README.md
├── requirements.txt
└── .gitignore
```