DROP DATABASE IF EXISTS sportsdb_project;

CREATE DATABASE sportsdb_project;
USE sportsdb_project;

-- Create leagues table
CREATE TABLE leagues (
    league_id INT PRIMARY KEY,
    league_name VARCHAR(100) NOT NULL,
    sport VARCHAR(50),
    country VARCHAR(100)
);

-- Create teams table
CREATE TABLE teams (
    team_id INT PRIMARY KEY,
    team_name VARCHAR(100) NOT NULL,
    short_name VARCHAR(50),
    league_id INT,
    stadium VARCHAR(100),
    formed_year INT,
    FOREIGN KEY (league_id)
        REFERENCES leagues (league_id)
);

-- Create matches table
CREATE TABLE matches (
    match_id INT PRIMARY KEY,
    league_id INT,
    season VARCHAR(20),
    match_name VARCHAR(150),
    match_date DATE,
    home_team_id INT,
    away_team_id INT,
    home_score INT,
    away_score INT,
    venue VARCHAR(150),
    FOREIGN KEY (league_id)
        REFERENCES leagues (league_id),
    FOREIGN KEY (home_team_id)
        REFERENCES teams (team_id),
    FOREIGN KEY (away_team_id)
        REFERENCES teams (team_id)
);