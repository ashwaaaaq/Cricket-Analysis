import pandas as pd
import os

def load_all_matches():
    try:
        base_dir = os.path.dirname(os.path.dirname(__file__))
        file_path = os.path.join(base_dir, "data", "IPL.xlsx")

        df = pd.read_excel(file_path)

        # Clean column names
        df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

        # =========================
        # HANDLE TEAM COLUMNS
        # =========================
        if "teams" in df.columns:
            df[['team1', 'team2']] = df['teams'].str.split(" vs ", expand=True)

        df.rename(columns={
            "team_1": "team1",
            "team_2": "team2",
            "match_type": "format",
            "result_/_status": "result"
        }, inplace=True)

        # =========================
        # CREATE WINNER COLUMN
        # =========================
        if "result" in df.columns:
            df["winner"] = df["result"].apply(
                lambda x: x.split(" won")[0] if isinstance(x, str) and "won" in x else "No Result"
            )
        else:
            df["winner"] = "No Result"

        # =========================
        # CLEAN DATE
        # =========================
        if "date" in df.columns:
            df["date"] = pd.to_datetime(df["date"], errors="coerce")

        return df

    except Exception as e:
        print("Error:", e)
        return pd.DataFrame()