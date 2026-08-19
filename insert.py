from app import app
from db import db
from datetime import datetime
from models import CrimeModel, IucrModel, BeatModel, WardModel, CommunityModel, DistrictModel 
from pipeline.clean import crime_data_clean, community_clean, ward_clean, police_beat_clean, iucr_clean, district_clean    

with app.app_context():
    
    df_c = community_clean()

    print("cleaned rows:", len(df_c))

    rows_cc = df_c.to_dict("records")
    db.session.execute(CommunityModel.__table__.insert(), rows_cc)
    db.session.commit()
    print("Inserted sucessfully CC")

    print("##################_______####################")
    df_w = ward_clean()

    print("cleaned rows:", len(df_w))
    rows_w = df_w.to_dict("records")
    db.session.execute(WardModel.__table__.insert(), rows_w)
    db.session.commit()
    print("Inserted sucessfully W")
    print("##################_______####################")
    
    df_p = police_beat_clean()
    print("cleaned rows:", len(df_p))
    rows_p = df_p.to_dict("records")
    db.session.execute(BeatModel.__table__.insert(), rows_p)
    db.session.commit()
    print("Inserted sucessfully PB")
    print("##################_______####################")
    
    df_i = iucr_clean()
    print("cleaned rows:", len(df_i))
    rows_i = df_i.to_dict("records")
    db.session.execute(IucrModel.__table__.insert(), rows_i)
    db.session.commit()
    print("Inserted sucessfully II")
    print("##################_______####################")
    
    df_d = district_clean()
    print("cleaned rows:", len(df_d))
    rows_d = df_d.to_dict("records")
    db.session.execute(DistrictModel.__table__.insert(), rows_d)
    db.session.commit()
    print("Inserted sucessfully DD")
    print("##################_______####################")

    df = crime_data_clean()
    print("cleaned rows:", len(df))
    df = df.astype(object).where(df.notna(), None)
    rows_c = df.to_dict("records")
    db.session.execute(CrimeModel.__table__.insert(), rows_c)
    db.session.commit()

    print("Inserted sucessfully")
    print("##################_______####################")
    
    
