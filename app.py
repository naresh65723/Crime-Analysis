from flask import Flask, render_template
from db import db

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///CCDATABASE.db"

db.init_app(app)

from models import CrimeModel, IucrModel, BeatModel, WardModel, CommunityModel, DistrictModel

@app.route("/home")
def home():
    return "<h1>welcome</h1>"

with app.app_context():
    db.create_all()


from analysis.analysis import analysis
from analysis.pattern import pattern
from analysis.reporting import reporting
analysis(app)
pattern(app)
reporting(app)
from curd import api
api.init_app(app)

from dashboard import dashboard_bp
app.register_blueprint(dashboard_bp)

@app.route("/")
def ui():
    return render_template("index.html")

@app.route("/crime/")
def crimedata():
    
    return render_template("crimedata.html")


if __name__ == "__main__":

    app.run(debug=True)
