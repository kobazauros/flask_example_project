from flask import Flask, render_template
from datetime import datetime

app = Flask(__name__)

@app.route('/')
def index():
    current_time = datetime.now()
    current_time = current_time.strftime("%Y-%m-%d %H:%M")
    codename = "kobazauros"
    current_status = "Green - 150W Stable"
    targets = [
        {"name": "Secure Parking Perimeter", "status": "COMPLETED", "priority": "HIGH"},
        {"name": "Ignore Rabbit Propaganda", "status": "COMPLETED", "priority": "LOW"},
        {"name": "Master Flask Templates",   "status": "IN PROGRESS", "priority": "CRITICAL"},
        {"name": "Deploy Database",          "status": "PENDING",     "priority": "MEDIUM"}
    ]
    return render_template('index.html', 
                           current_time=current_time, 
                           user=codename,
                           status=current_status,
                           targets=targets)
if __name__ == '__main__':
    current_time = datetime.now()
    print(current_time.strftime("%Y-%m-%d %H:%M"))
    app.run(debug=True)
