import requests
import mysql.connector

DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "your_password_here",
    "database": "sportsdb_project"
}

API_KEY = "123"
LEAGUE_ID = 4328
LEAGUE_NAME = "English Premier League"
SEASON = "2023-2024"

conn = mysql.connector.connect(**DB_CONFIG)
cursor = conn.cursor()

cursor.execute("""
    INSERT INTO leagues (league_id, league_name, sport, country)
    VALUES (%s, %s, %s, %s)
    ON DUPLICATE KEY UPDATE 
        league_name = VALUES(league_name),
        sport = VALUES(sport),
        country = VALUES(country)
""", (LEAGUE_ID, LEAGUE_NAME, "Soccer", "England"))

teams_url = f"https://www.thesportsdb.com/api/v1/json/{API_KEY}/search_all_teams.php?l=English%20Premier%20League"
teams_data = requests.get(teams_url).json()

print("Teams found:", len(teams_data.get("teams", [])))

for team in teams_data.get("teams", []):
    cursor.execute("""
        INSERT INTO teams (team_id, team_name, short_name, league_id, stadium, formed_year)
        VALUES (%s, %s, %s, %s, %s, %s)
        ON DUPLICATE KEY UPDATE
            team_name = VALUES(team_name),
            short_name = VALUES(short_name),
            stadium = VALUES(stadium),
            formed_year = VALUES(formed_year)
    """, (
        int(team["idTeam"]),
        team["strTeam"],
        team.get("strTeamShort"),
        LEAGUE_ID,
        team.get("strStadium"),
        team.get("intFormedYear")
    ))

matches_url = f"https://www.thesportsdb.com/api/v1/json/{API_KEY}/eventsseason.php?id={LEAGUE_ID}&s={SEASON}"
matches_data = requests.get(matches_url).json()

print("Matches found:", len(matches_data.get("events", [])))

for match in matches_data.get("events", []):
    home_team_id = match.get("idHomeTeam")
    away_team_id = match.get("idAwayTeam")

    if not home_team_id or not away_team_id:
        continue

    # 🔹 Ensure HOME team exists
    cursor.execute("SELECT team_id FROM teams WHERE team_id = %s", (home_team_id,))
    if not cursor.fetchone():
        cursor.execute("""
            INSERT INTO teams (team_id, team_name, league_id)
            VALUES (%s, %s, %s)
        """, (
            int(home_team_id),
            match.get("strHomeTeam"),
            LEAGUE_ID
        ))
        print(f"Added missing team: {match.get('strHomeTeam')}")

    # 🔹 Ensure AWAY team exists
    cursor.execute("SELECT team_id FROM teams WHERE team_id = %s", (away_team_id,))
    if not cursor.fetchone():
        cursor.execute("""
            INSERT INTO teams (team_id, team_name, league_id)
            VALUES (%s, %s, %s)
        """, (
            int(away_team_id),
            match.get("strAwayTeam"),
            LEAGUE_ID
        ))
        print(f"Added missing team: {match.get('strAwayTeam')}")

    # 🔹 Now insert match
    cursor.execute("""
        INSERT INTO matches (
            match_id, league_id, season, match_name, match_date,
            home_team_id, away_team_id, home_score, away_score, venue
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        ON DUPLICATE KEY UPDATE
            home_score = VALUES(home_score),
            away_score = VALUES(away_score),
            venue = VALUES(venue)
    """, (
        int(match["idEvent"]),
        LEAGUE_ID,
        SEASON,
        match["strEvent"],
        match["dateEvent"],
        int(home_team_id),
        int(away_team_id),
        match.get("intHomeScore"),
        match.get("intAwayScore"),
        match.get("strVenue")
    ))

conn.commit()
cursor.close()
conn.close()

print("✅ Data loaded successfully!")