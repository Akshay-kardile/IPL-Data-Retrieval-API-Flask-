Cricket Record System API

A Flask-based Cricket Record System that provides IPL team records and team-vs-team statistics using REST API endpoints.

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Flask](https://img.shields.io/badge/Flask-Framework-green)
![REST API](https://img.shields.io/badge/REST-API-orange)
![IPL](https://img.shields.io/badge/Cricket-IPL-red)

---

Table of Contents

* [Features](#-features)
* [Tech Stack](#-tech-stack)
* [Project Structure](#-project-structure)
* [Installation](#-installation)
* [How to Run](#-how-to-run)
* [API Endpoints](#-api-endpoints)
* [Sample Output](#-sample-output)
* [Concepts Used](#-concepts-used)
* [Conclusion](#-conclusion)

---

Features

Cricket Statistics

* View all IPL teams
* Compare two IPL teams
* Fetch team-wise records
* REST API support
* JSON response generation
* Query parameter handling

---

Tech Stack

| Technology  | Purpose             |
| ----------- | ------------------- |
| Python      | Backend Programming |
| Flask       | Web Framework       |
| JSON        | API Response Format |
| IPL Dataset | Cricket Records     |

---

Project Structure

```text
cricket-record-system/
│
├── app.py
├── ipl.py
├── README.md
└── requirements.txt
```

---

Installation

# Step 1: Clone Repository

```bash
git clone <repository-link>
```

# Step 2: Open Project Folder

```bash
cd cricket-record-system
```

# Step 3: Install Flask

```bash
pip install flask
```

---

 How to Run

Run the Flask application:

```bash
python app.py
```

Server starts at:

```text
http://127.0.0.1:5000
```

---

 API Endpoints

# Home Route

##Endpoint

```http
GET /
```

## Response

```text
Cricket Record System
```

---

# Get All Teams

## Endpoint

```http
GET /api/teams
```

## Example

```text
http://127.0.0.1:5000/api/teams
```

---

Team vs Team Record

## Endpoint

```http
GET /api/team_vs_team?team1=MI&team2=CSK
```

## Example

```text
http://127.0.0.1:5000/api/team_vs_team?team1=MI&team2=CSK
```

---

# All Records of Team

## Endpoint

```http
GET /api/all_records?team=MI
```

## Example

```text
http://127.0.0.1:5000/api/all_records?team=MI
```

---

# Team API

# Endpoint

```http
GET /api/teamAPI?team=CSK
```

# Example

```text
http://127.0.0.1:5000/api/teamAPI?team=CSK
```

---

 Sample Output

# Teams API Output

```json
[
  "Mumbai Indians",
  "Chennai Super Kings",
  "Royal Challengers Bangalore"
]
```

---

## Team vs Team Output

```json
{
  "team1": "MI",
  "team2": "CSK",
  "matches": 35,
  "team1_wins": 20,
  "team2_wins": 15
}
```

---

#  Concepts Used

* Flask Routing
* REST API
* Query Parameters
* JSON Response
* Backend Development
* Cricket Data Analysis

---

#  Author

## Akshay Kardile

Artificial Intelligence Student
Python & Data Science Enthusiast

---

# ✅ Conclusion

This project demonstrates how to build a Flask REST API for IPL cricket statistics. It helps in understanding backend development, Flask routing, APIs, and JSON data handling.
