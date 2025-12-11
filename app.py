from flask import redirect, url_for
from fitness import create_app
from fitness.models import db   # <-- ADD THIS

app = create_app()

# 🚀 Create all database tables if they do not exist
with app.app_context():
    db.create_all()

@app.route('/')
def index():
    return redirect(url_for('auth.login'))  # or dashboard.dashboard

if __name__ == "__main__":
    app.run(debug=True)
