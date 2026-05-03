import requests

API_KEY = "aec20f8ce2mshdd020e25664de7cp11eb10jsn037bac284006"
API_HOST = "cricbuzz-cricket.p.rapidapi.com"

headers = {
    "X-RapidAPI-Key": API_KEY,
    "X-RapidAPI-Host": API_HOST
}

def get_live_matches():
    url = "https://cricbuzz-cricket.p.rapidapi.com/matches/v1/live"

    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        print("API ERROR:", response.text)
        return []

    data = response.json()

    matches = []

    try:
        for type_match in data.get("typeMatches", []):
            for series in type_match.get("seriesMatches", []):
                series_wrapper = series.get("seriesAdWrapper")

                if not series_wrapper:
                    continue

                for match in series_wrapper.get("matches", []):
                    info = match.get("matchInfo", {})
                    score = match.get("matchScore", {})

                    team1 = info.get("team1", {}).get("teamName", "N/A")
                    team2 = info.get("team2", {}).get("teamName", "N/A")
                    status = info.get("status", "N/A")

                    matches.append({
                        "team1": team1,
                        "team2": team2,
                        "status": status,
                        "score": str(score)
                    })

    except Exception as e:
        print("ERROR:", e)

    return matches