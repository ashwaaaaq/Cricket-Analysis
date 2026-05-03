CREATE TABLE IF NOT EXISTS players (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    team TEXT,
    role TEXT,
    runs INTEGER,
    wickets INTEGER
);

CREATE TABLE IF NOT EXISTS matches (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    team1 TEXT,
    team2 TEXT,
    score TEXT,
    status TEXT
);


#Top Run Scorers
SELECT name, runs
FROM players
ORDER BY runs DESC
LIMIT 5;

#Role count
SELECT role, COUNT(*) as total
FROM players
GROUP BY role;

#Team Performnace
SELECT team, SUM(runs) as total_runs
FROM players
GROUP BY team
ORDER BY total_runs DESC;

if st.button("Top Players"):
    query = "SELECT name, runs FROM players ORDER BY runs DESC LIMIT 5"

if st.button("Role Count"):
    query = "SELECT role, COUNT(*) as total FROM players GROUP BY role"