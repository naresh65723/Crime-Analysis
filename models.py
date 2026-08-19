from db import db
from flask_restful import Resource, Api, reqparse, fields, marshal_with, abort
from datetime import datetime

api = Api()

class CrimeModel(db.Model):
    __tablename__ = "chicago_crime_data"

    id = db.Column(db.Integer, primary_key = True, autoincrement=True)
    case_number = db.Column(db.String(50), unique = True)
    date = db.Column(db.DateTime)
    block = db.Column(db.String(100))
    iucr_code = db.Column(db.Integer, db.ForeignKey("iucr_codes.iucr_code"))
    primary_type = db.Column(db.String(100))
    description = db.Column(db.String(250))
    location_desc = db.Column(db.String(120))
    arrest = db.Column(db.Boolean)
    domestic = db.Column(db.Boolean)
    beat_num = db.Column(db.Integer, db.ForeignKey("police_beat_info.beat_num"))
    district_code = db.Column(db.Integer, db.ForeignKey("district_ps_info.district_code"))
    ward_no = db.Column(db.Integer, db.ForeignKey("ward_offices.ward_no"))
    community_code = db.Column(db.Integer, db.ForeignKey("city_community.community_code"))
    fbi_code = db.Column(db.String(25))
    x_coordinate = db.Column(db.Float)
    y_coordinate = db.Column(db.Float)
    year = db.Column(db.Integer)
    date_of_update = db.Column(db.DateTime)
    latitude = db.Column(db.Float)
    longitude = db.Column(db.Float)
    location = db.Column(db.String(100))
    Month = db.Column(db.Integer)
    Day_of_week = db.Column(db.String(20))
    Hour = db.Column(db.Integer)

    iucr_codes = db.relationship("IucrModel", back_populates = "chicago_crime_data")
    police_beat_info = db.relationship("BeatModel", back_populates = "chicago_crime_data")
    ward_offices = db.relationship("WardModel", back_populates = "chicago_crime_data")
    city_community = db.relationship("CommunityModel", back_populates = "chicago_crime_data")
    district_ps_info = db.relationship("DistrictModel", back_populates = "chicago_crime_data")

class IucrModel(db.Model):
    __tablename__ = "iucr_codes"

    iucr_code = db.Column(db.Integer, primary_key=True)
    primary_type = db.Column(db.String(100))
    description = db.Column(db.String(250))
    index_code = db.Column(db.String(50))

    chicago_crime_data = db.relationship("CrimeModel", back_populates = "iucr_codes")

class BeatModel(db.Model):
    __tablename__ = "police_beat_info"

    district = db.Column(db.Integer)
    sector = db.Column(db.Integer)
    beat = db.Column(db.String(50))
    beat_num = db.Column(db.Integer, primary_key=True)
    chicago_crime_data = db.relationship("CrimeModel", back_populates = "police_beat_info")

class WardModel(db.Model):
    __tablename__ = "ward_offices"

    ward_no = db.Column(db.Integer, primary_key=True)
    alderman = db.Column(db.String(70))
    address = db.Column(db.String(150))
    city = db.Column(db.String(50))
    state = db.Column(db.String(25))
    zipcode = db.Column(db.Integer)
    ward_phone = db.Column(db.String(50))
    ward_fax = db.Column(db.String(50))
    email = db.Column(db.String(100))
    website = db.Column(db.String(150))
    location = db.Column(db.String(110))
    city_hall_address = db.Column(db.String(250))
    city_hall_city = db.Column(db.String(50))
    city_hall_state = db.Column(db.String(50))
    city_hall_zipcode = db.Column(db.Integer)
    city_hall_phone = db.Column(db.String(50))
    chicago_crime_data = db.relationship("CrimeModel", back_populates = "ward_offices")

class CommunityModel(db.Model):
    __tablename__ = "city_community"

    community_code = db.Column(db.Integer, primary_key=True)
    community_name = db.Column(db.String(70))
    population = db.Column(db.Integer)
    area_aqmile = db.Column(db.Float)
    area_sqkm = db.Column(db.Float)
    desity_per_sqmi = db.Column(db.Float)
    desity_per_sqkm = db.Column(db.Float)
    chicago_crime_data = db.relationship("CrimeModel", back_populates = "city_community")
    
class DistrictModel(db.Model):
    __tablename__ = "district_ps_info"

    district_code = db.Column(db.Integer, primary_key=True)
    district_name = db.Column(db.String(70))
    address = db.Column(db.String(170))
    city = db.Column(db.String(70))
    state = db.Column(db.String(70))
    zip = db.Column(db.Integer)
    website = db.Column(db.String(170))
    phone = db.Column(db.String(70))
    fax = db.Column(db.String(70))
    tty = db.Column(db.String(70))
    x_coordinate = db.Column(db.Float)
    y_coordinate = db.Column(db.Float)
    latitude = db.Column(db.Float)
    longitude = db.Column(db.Float)
    location = db.Column(db.String(150))

    chicago_crime_data = db.relationship("CrimeModel", back_populates = "district_ps_info")
    






    
