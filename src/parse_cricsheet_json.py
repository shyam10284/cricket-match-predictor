import json
import pandas as pd
from pathlib import Path
print(">>> SCRIPT STARTED <<<")

CRICSHEET_PATH = Path("data/raw/cricsheet/mens")
OUT_PATH = Path("data/processed/ipl_mens_matches_clean.csv")

def parse_match(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    info = data.get("info", {})
    outcome = info.get("outcome", {})

    match = {}

    match["match_id"] = file_path.stem
    match["gender"] = "male"

    # date
    dates = info.get("dates", [])
    match["date"] = dates[0] if dates else None

    # season
    match["season"] = pd.to_datetime(match["date"]).year if match["date"] else None

    # teams
    teams = info.get("teams", [])
    match["team1"] = teams[0] if len(teams) > 0 else None
    match["team2"] = teams[1] if len(teams) > 1 else None

    # venue
    venue = info.get("venue", "")
    match["venue"] = venue
    match["city"] = venue.split(",")[0] if venue else None

    # toss
    toss = info.get("toss", {})
    match["toss_winner"] = toss.get("winner")
    match["toss_decision"] = toss.get("decision")

    # result (always exists logically)
    match["result"] = outcome.get("result", "normal")

    # winner
    match["winner"] = outcome.get("winner")

    # margins
    by = outcome.get("by", {})
    match["win_by_runs"] = by.get("runs", 0)
    match["win_by_wickets"] = by.get("wickets", 0)

    return match

def main():
    rows = []

    files = list(CRICSHEET_PATH.rglob("*.json"))

    if not files:
        raise RuntimeError("❌ No JSON files found anywhere under mens folder")

    print(f"Found {len(files)} men's IPL JSON files")

    for file in files:
        try:
            row = parse_match(file)
            rows.append(row)
        except Exception as e:
            print("Error parsing:", file, e)

    df = pd.DataFrame(rows)

    df = df[df["winner"].notna()]
    df = df[df["result"] == "normal"]

    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df = df.sort_values("date").reset_index(drop=True)

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUT_PATH, index=False)

    print("✅ CLEAN MEN'S IPL DATASET CREATED")
    print("Rows:", df.shape[0])
    print("Saved at:", OUT_PATH)

    print(">>> ENTERED MAIN <<<")

    print("CRICSHEET_PATH =", CRICSHEET_PATH.resolve())
    print("Path exists:", CRICSHEET_PATH.exists())

    files = list(CRICSHEET_PATH.rglob("*.json"))
    print("JSON files found:", len(files))

if __name__ == "__main__":
    main()