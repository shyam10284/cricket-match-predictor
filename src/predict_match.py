import pandas as pd
import joblib
from pathlib import Path

PROJECT_ROOT = Path(r"D:\Users\harkh\Cricket Project")

DATA_PATH = PROJECT_ROOT / "data" / "processed" / "ipl_master_dataset_advanced.csv"
MODEL_PATH = PROJECT_ROOT / "models" / "ipl_model.pkl"

# load model & data
model = joblib.load(MODEL_PATH)
data = pd.read_csv(DATA_PATH)

def main():
    print("\n🏏 IPL MATCH PREDICTOR\n")

    toss = int(input("Did Team 1 win toss? (1 = Yes, 0 = No): "))
    home = int(input("Is Team 1 playing at home venue? (1 = Yes, 0 = No): "))

    team1_wr = data["team1_win_rate"].mean()
    team2_wr = data["team2_win_rate"].mean()

    features = pd.DataFrame([{
        "Year": 2024,
        "team1_win_rate": team1_wr,
        "team2_win_rate": team2_wr,
        "team1_win_rate_roll5": team1_wr,
        "team2_win_rate_roll5": team2_wr,
        "team1_win_rate_roll10": team1_wr,
        "team2_win_rate_roll10": team2_wr,
        "avg_team1_win_rate": team1_wr,
        "avg_team2_win_rate": team2_wr,
        "avg_toss_advantage": data["avg_toss_advantage"].mean(),
        "toss_win_team1": toss,
        "team1_home": home
    }])

    prob = model.predict_proba(features)[0][1]

    print("\n📊 Prediction Result")
    print(f"Team 1 Win Probability: {prob*100:.2f}%")

    if prob >= 0.5:
        print("🏆 Predicted Winner: Team 1")
    else:
        print("🏆 Predicted Winner: Team 2")

if __name__ == "__main__":
    main()
