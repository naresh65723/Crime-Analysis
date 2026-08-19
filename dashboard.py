from flask import Blueprint, render_template
import pandas as pd
from db import db
from models import CrimeModel, IucrModel, BeatModel, WardModel, CommunityModel, DistrictModel
from sqlalchemy import func
dashboard_bp = Blueprint("dashboard", __name__)
@dashboard_bp.route("/dashboard/")
def dashboard():
    #crimes = db.session.query(func.count(CrimeModel.id)).scalar()
    #arrests = db.session.query(db.func.sum(CrimeModel.id)).filter(CrimeModel.arrest == True).scalar()
    crimes = CrimeModel.query.count()
    arrests = CrimeModel.query.filter_by(arrest=True).count()
    if arrests is None:
        arrests = 0

    if crimes > 0:
        arrest_rate = round((arrests / crimes) * 100, 2)
    else:
        arrest_rate = 0

    yearly_crime = db.session.query(CrimeModel.year,func.count(CrimeModel.id)
                                   ).filter(CrimeModel.year.isnot(None)
                                   ).group_by(CrimeModel.year
                                   ).order_by(CrimeModel.year
                                   ).all()
    years = [row[0] for row in yearly_crime]
    counts = [row[1] for row in yearly_crime]


    category = db.session.query(CrimeModel.primary_type,func.count(CrimeModel.id)
                                   ).filter(CrimeModel.primary_type.isnot(None)
                                   ).group_by(CrimeModel.primary_type
                                   ).order_by(func.count(CrimeModel.id).desc()
                                   ).limit(10).all()
    categories = [row[0] for row in category]
    y_counts = [row[1] for row in category]


    community = db.session.query(CrimeModel.primary_type,func.count(CrimeModel.id)
                                   ).filter(CrimeModel.community_code.isnot(None)
                                   ).group_by(CrimeModel.community_code
                                   ).order_by(func.count(CrimeModel.id).desc()
                                   ).limit(10).all()
    community_codes = [row[0] for row in community]
    c_counts = [row[1] for row in community]



    hourly_c = db.session.query(CrimeModel.Hour,func.count(CrimeModel.id)
                                   ).filter(CrimeModel.Hour.isnot(None)
                                   ).group_by(CrimeModel.Hour
                                   ).order_by(CrimeModel.Hour).all()
                    
    hours = [row[0] for row in hourly_c]
    h_counts = [row[1] for row in hourly_c]
    
    communities = CommunityModel.query.all()
    community_map = {str(c.community_code): c.community_name
                     for c in communities }

    community_names = [ community_map.get(str(code), "Unknown")
                        for code in community_codes]

    return render_template("dashboard.html",

                            crimes=crimes,
                            arrests=arrests,
                            arrest_rate=arrest_rate,
                            years=years,
                            counts=counts,
                            categories=categories,
                            y_counts=y_counts,
                            c_counts=c_counts,
                            hours = hours,
                            h_counts = h_counts
                           
                        )
                        
                            
                     






    
