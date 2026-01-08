from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI
import pandas as pd
import joblib
from pathlib import Path

app = FastAPI(title="IPL Match Predictor")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # allow frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -------------------------
# PATHS
# -------------------------
PROJECT_ROOT = Path(r"D:\Users\harkh\Cricket Project")
DATA_PATH = PROJECT_ROOT / "data" / "processed" / "ipl_master_dataset_advanced.csv"
MODEL_PATH = PROJECT_ROOT / "models" / "ipl_model.pkl"

# -------------------------
# LOAD DATA & MODEL
# -------------------------
data = pd.read_csv(DATA_PATH)

# ensure Year is numeric
if "Year" in data.columns:
    data["Year"] = pd.to_datetime(data["Year"]).dt.year

model = joblib.load(MODEL_PATH)

# -------------------------
# API ROUTES
# -------------------------
@app.get("/")
def home():
    return {"message": "🏏 IPL Match Predictor API is running"}

@app.get("/predict")
def predict_match(
    team1: str,
    team2: str,
    toss_win_team1: int,
    team1_home: int,
    season: int
):
    # if season < 2008 or season > 2024:
    # return {
    #     "error": "Season must be between 2008 and 2024"
    # }

    # average stats (baseline approach)
    t1_wr = data["team1_win_rate"].mean()
    t2_wr = data["team2_win_rate"].mean()

    t1_r5 = data["team1_win_rate_roll5"].mean()
    t2_r5 = data["team2_win_rate_roll5"].mean()

    t1_r10 = data["team1_win_rate_roll10"].mean()
    t2_r10 = data["team2_win_rate_roll10"].mean()

    avg_t1 = data["avg_team1_win_rate"].mean()
    avg_t2 = data["avg_team2_win_rate"].mean()

    avg_toss = data["avg_toss_advantage"].mean()

    features = pd.DataFrame([{
        "Year": season,
        "team1_win_rate": t1_wr,
        "team2_win_rate": t2_wr,
        "team1_win_rate_roll5": t1_r5,
        "team2_win_rate_roll5": t2_r5,
        "team1_win_rate_roll10": t1_r10,
        "team2_win_rate_roll10": t2_r10,
        "avg_team1_win_rate": avg_t1,
        "avg_team2_win_rate": avg_t2,
        "avg_toss_advantage": avg_toss,
        "toss_win_team1": toss_win_team1,
        "team1_home": team1_home
    }])

    prob = model.predict_proba(features)[0][1]
    winner = team1 if prob >= 0.5 else team2

    return {
        "Team 1": team1,
        "Team 2": team2,
        "Team 1 win probability (%)": round(prob * 100, 2),
        "Predicted Winner": winner
    }
