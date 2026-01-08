import pandas as pd
from pathlib import Path

# paths
MATCHES_PATH = Path("data/processed/ipl_mens_matches_clean.csv")
OUT_PATH = Path("data/processed/ipl_master_dataset.csv")

def main():
    df = pd.read_csv(MATCHES_PATH)

    # convert date
    df["date"] = pd.to_datetime(df["date"])
    df["Year"] = df["date"].dt.year

    # ---------------------------
    # Toss feature
    # ---------------------------
    df["toss_win_team1"] = (df["toss_winner"] == df["team1"]).astype(int)

    # ---------------------------
    # Venue familiarity
    # ---------------------------
    venue_played = set()
    team1_home = []

    for _, row in df.iterrows():
        key = (row["team1"], row["venue"])
        team1_home.append(1 if key in venue_played else 0)
        venue_played.add(key)

    df["team1_home"] = team1_home

    # ---------------------------
    # Win rate features
    # ---------------------------
    wins = {}
    matches = {}

    team1_wr = []
    team2_wr = []

    for _, row in df.iterrows():
        t1, t2 = row["team1"], row["team2"]

        team1_wr.append(wins.get(t1, 0) / matches.get(t1, 1))
        team2_wr.append(wins.get(t2, 0) / matches.get(t2, 1))

        matches[t1] = matches.get(t1, 0) + 1
        matches[t2] = matches.get(t2, 0) + 1

        if row["winner"] == t1:
            wins[t1] = wins.get(t1, 0) + 1
        else:
            wins[t2] = wins.get(t2, 0) + 1

    df["team1_win_rate"] = team1_wr
    df["team2_win_rate"] = team2_wr

    # ---------------------------
    # Target
    # ---------------------------
    df["target"] = (df["winner"] == df["team1"]).astype(int)

    # ---------------------------
    # FINAL DATASET (LIKE YOUR NOTEBOOK)
    # ---------------------------
    final_df = df[
        [
            "Year",
            "team1_win_rate",
            "team2_win_rate",
            "toss_win_team1",
            "team1_home",
            "target",
        ]
    ]

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    final_df.to_csv(OUT_PATH, index=False)

    print("✅ IPL MASTER DATASET CREATED")
    print("Shape:", final_df.shape)
    print(final_df.head())

if __name__ == "__main__":
    main()
