# SportsDB MySQL Analytics Project

## Overview

This project demonstrates building a relational database using MySQL and integrating real-world sports data from TheSportsDB API.

## Technologies

* MySQL
* Python (requests, mysql-connector)
* REST API

## Features

* Designed relational schema with foreign keys
* Pulled real data from API
* Handled incomplete API data by dynamically inserting missing records
* Maintained referential integrity
* Wrote SQL queries for analysis

## Example Queries

* Match results
* Home match counts per team
* Win/Loss/Draw classification
* Multi-table joins

## Key Takeaways

* API integration
* Data validation
* SQL joins and aggregations
* Real-world debugging

## How to Run

1. Run `schema.sql`
2. Update DB credentials in `load_data.py`
3. Run:

   ```bash
   python load_data.py
   ```
