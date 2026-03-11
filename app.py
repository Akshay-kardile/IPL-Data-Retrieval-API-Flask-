from flask import Flask, jsonify , request
import ipl

app= Flask(__name__)

@app.route('/')
def home():
    return 'Cricket Record System'

@app.route('/api/teams')
def teams():
    teams=ipl.teams_API()
    return jsonify(teams)   

@app.route('/api/team_vs_team')
def team_vs_team():
    team1=request.args.get('team1')
    team2=request.args.get('team2')
    response=ipl.team_vs_team(team1,team2)
    return jsonify(response)

@app.route('/api/all_records')
def all_records():
    team=request.args.get('team')
    response=ipl.all_record(team)
    return jsonify(response)

@app.route('/api/teamAPI')

def teamAPI():
    team = request.args.get('team')
    resonse=ipl.teamAPI(team)
    return jsonify(resonse)

app.run(debug=True)