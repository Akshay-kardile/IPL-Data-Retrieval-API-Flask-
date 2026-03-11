import pandas as pd 
import numpy as np
import json
from flask import jsonify

ipl_matches = "https://docs.google.com/spreadsheets/d/e/2PACX-1vRy2DUdUbaKx_Co9F0FSnIlyS-8kp4aKv_I0-qzNeghiZHAI_hw94gKG22XTxNJHMFnFVKsO4xWOdIs/pub?gid=1655759976&single=true&output=csv"
matches= pd.read_csv(ipl_matches)

def teams_API():
    teams=list(set(list(matches['Team1']) + list(matches['Team2'])))
    teams_dict={
        'teams':teams
    }
    return teams_dict

def team_vs_team(team1,team2):
    temp_df = matches[
    ((matches['Team1'] == team1) & (matches['Team2'] == team2)) |
    ((matches['Team1'] == team2) & (matches['Team2'] == team1))
    ]

    total_matches=temp_df.shape[0]

    matches_won_team1= temp_df['WinningTeam'].value_counts().get(team1,0)
    matches_won_team2= temp_df['WinningTeam'].value_counts().get(team2,0)

    draws=total_matches - (matches_won_team1+matches_won_team2)
    response={
        'total matches': str(total_matches),
        team1 +' win matches ': str(matches_won_team1),
        team2+ ' win matches ': str(matches_won_team2),
        'Draws': str(draws)
    }
    return response

def all_record(team):
    df=matches[(matches['Team1']==team) | (matches['Team2']==team)].copy()
    mp=df.shape[0]
    won=df[df.WinningTeam==team].shape[0]
    nr=df[df.WinningTeam.isnull()].shape[0]
    loss=mp-(won+nr)
    nt=df[(df.MatchNumber=='Final') & (df.WinningTeam==team)].shape[0]
    return {'matchesplayed': mp ,
            'won': won,
            'loss':loss,    
            'noResult':nr,
                'title':nt }
    
def teamAPI(team,match=matches):
        df = match[(match['Team1'] == team) | (match['Team2'] == team)].copy()
        self_record = all_record(team)
        TEAMS = match.Team1.unique()
        against = {team2: team_vs_team(team, team2) for team2 in TEAMS}
        data = {
             team:{
                'overall': self_record,
                'against': against
            }
        }
        return data
