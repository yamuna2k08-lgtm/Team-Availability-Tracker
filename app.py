from flask import Flask, render_template, request, redirect, url_for
import json, os

app = Flask(__name__)
DATA_FILE = 'team.json'

DEFAULT_TEAM = [
    {"name": "Yamuna", "role": "Developer", "status": "Available"},
    {"name": "Priya", "role": "Designer", "status": "Busy"},
    {"name": "Rahul", "role": "Manager", "status": "In a Meeting"},
    {"name": "Sara", "role": "Tester", "status": "Offline"},
]

def load_team():
    if not os.path.exists(DATA_FILE):
        save_team(DEFAULT_TEAM)
        return DEFAULT_TEAM
    with open(DATA_FILE) as f:
        return json.load(f)

def save_team(team):
    with open(DATA_FILE, 'w') as f:
        json.dump(team, f, indent=2)

@app.route('/')
def index():
    team = load_team()
    filter_status = request.args.get('status', 'All')
    if filter_status != 'All':
        team = [m for m in team if m['status'] == filter_status]
    return render_template('index.html', team=team, filter_status=filter_status)

@app.route('/update', methods=['POST'])
def update():
    team = load_team()
    name = request.form.get('name')
    status = request.form.get('status')
    for m in team:
        if m['name'] == name:
            m['status'] = status
    save_team(team)
    return redirect(url_for('index'))

@app.route('/add', methods=['POST'])
def add():
    team = load_team()
    name = request.form.get('new_name')
    role = request.form.get('new_role')
    status = request.form.get('new_status')
    if name and role:
        team.append({"name": name, "role": role, "status": status})
        save_team(team)
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
