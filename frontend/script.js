async function predict() {
    const team1 = document.getElementById("team1").value;
    const team2 = document.getElementById("team2").value;
    const season = document.getElementById("season").value;
    const toss = document.getElementById("toss").value;
    const home = document.getElementById("home").value;

    // API URL
    const url = `http://127.0.0.1:8000/predict?` +
        `team1=${team1}&team2=${team2}` +
        `&season=${season}` +
        `&toss_win_team1=${toss}` +
        `&team1_home=${home}`;

    try {
        const response = await fetch(url);
        const data = await response.json();

        document.getElementById("result").innerHTML =
            `🏆 <strong>${data["Predicted Winner"]}</strong><br>
             Team 1 Win Probability: ${data["Team 1 win probability (%)"]}%`;
    } catch (error) {
        document.getElementById("result").innerText =
            "❌ Error connecting to backend API";
    }
}
