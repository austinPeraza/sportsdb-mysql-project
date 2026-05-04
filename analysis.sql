USE sportsdb_project;
-- Verify data was loaded
SELECT COUNT(*) AS total_leagues FROM leagues;
SELECT COUNT(*) AS total_teams FROM teams;
SELECT COUNT(*) AS total_matches FROM matches;

-- Preview sample data
SELECT * FROM teams;
SELECT * FROM matches;


-- Retrieve match results with scores and dates
SELECT 
    match_name,
    match_date,
    home_score,
    away_score
FROM matches;

-- Count how many home matches each team has played
-- LEFT JOIN ensures teams with 0 matches are included
SELECT 
    t.team_name,
    COUNT(m.match_id) AS home_matches
FROM teams t
LEFT JOIN matches m 
    ON t.team_id = m.home_team_id
GROUP BY t.team_name
ORDER BY home_matches DESC;

-- Determine match outcomes using score comparison
-- CASE statement labels each match result
SELECT 
    match_name,
    home_score,
    away_score,
    CASE
        WHEN home_score > away_score THEN 'Home Win'
        WHEN home_score < away_score THEN 'Away Win'
        ELSE 'Draw'
    END AS result
FROM matches;

-- Show matches with readable home and away team names
-- This joins the matches table to the teams table twice:
-- once for the home team and once for the away team
SELECT 
    m.match_name,
    ht.team_name AS home_team,
    at.team_name AS away_team,
    m.match_date,
    m.home_score,
    m.away_score
FROM matches m
JOIN teams ht 
    ON m.home_team_id = ht.team_id
JOIN teams at 
    ON m.away_team_id = at.team_id
ORDER BY m.match_date;
