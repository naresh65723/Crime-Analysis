from db import db
from flask_restful import Resource, Api, reqparse, fields, marshal_with, abort
from datetime import datetime
from models import CrimeModel, IucrModel, BeatModel, WardModel, CommunityModel, DistrictModel

api = Api()


def normalize_datetime_value(value):
    if value in (None, "", "null"):
        return None

    if isinstance(value, datetime):
        return value

    if isinstance(value, str):
        value = value.strip()
        if not value:
            return None

        for fmt in (
            "%Y-%m-%d %H:%M:%S",
            "%Y-%m-%d %H:%M:%S.%f",
            "%Y-%m-%dT%H:%M:%S",
            "%Y-%m-%dT%H:%M:%S.%f",
            "%Y-%m-%d",
        ):
            try:
                return datetime.strptime(value, fmt)
            except ValueError:
                continue

        try:
            return datetime.fromisoformat(value.replace("Z", "+00:00"))
        except ValueError:
            pass

    raise ValueError(f"Invalid datetime value: {value!r}")


chicago_crime_data_args = reqparse.RequestParser()

chicago_crime_data_args.add_argument(
    "id", type = int
    )
chicago_crime_data_args.add_argument(
    "case_number", type = str
    )
chicago_crime_data_args.add_argument(
    "date", type = str
    )
chicago_crime_data_args.add_argument(
    "block", type = str
    )
chicago_crime_data_args.add_argument(
    "iucr_code", type = int
    )
chicago_crime_data_args.add_argument(
    "primary_type", type = str
    )
chicago_crime_data_args.add_argument(
    "description", type = str
    )
chicago_crime_data_args.add_argument(
    "location_desc", type = str
    )
chicago_crime_data_args.add_argument(
    "arrest", type = bool
    )
chicago_crime_data_args.add_argument(
    "domestic", type = bool
    )
chicago_crime_data_args.add_argument(
    "beat_num", type = int
    )
chicago_crime_data_args.add_argument(
    "district_code", type = int
    )
chicago_crime_data_args.add_argument(
    "ward_no", type = int
    )
chicago_crime_data_args.add_argument(
    "community_code", type = int
    )
chicago_crime_data_args.add_argument(
    "fbi_code", type = str
    )
chicago_crime_data_args.add_argument(
    "x_coordinate", type = float
    )
chicago_crime_data_args.add_argument(
    "y_coordinate", type = float
    )
chicago_crime_data_args.add_argument(
    "year", type = int
    )
chicago_crime_data_args.add_argument(
    "date_of_update", type = str
    )
chicago_crime_data_args.add_argument(
    "latitude", type = float
    )
chicago_crime_data_args.add_argument(
    "longitude", type = float
    )
chicago_crime_data_args.add_argument(
    "location", type = str
    )
chicago_crime_data_args.add_argument(
    "Month", type = int
    )
chicago_crime_data_args.add_argument(
    "Day_of_week", type = str
    )
chicago_crime_data_args.add_argument(
    "Hour", type = int
    )

crimesFields = {
    "id": fields.Integer,
    "case_number": fields.String,
    "date": fields.DateTime,
    "block": fields.String,
    "iucr_code": fields.Integer,
    "primary_type": fields.String,
    "description": fields.String,
    "location_desc": fields.String,
    "arrest": fields.Boolean,
    "domestic": fields.Boolean,
    "beat_num": fields.Integer,
    "district_code": fields.Integer,
    "ward_no": fields.Integer,
    "community_code": fields.Integer,
    "fbi_code": fields.String,
    "x_coordinate": fields.Float,
    "y_coordinate": fields.Float,
    "year": fields.Integer,
    "date_of_update": fields.DateTime,
    "latitude": fields.Float,
    "longitude": fields.Float,
    "location": fields.String,
    "Month": fields.Integer,
    "Day_of_week": fields.String,
    "Hour": fields.Integer
}

class Crimes(Resource):
    @marshal_with(crimesFields)
    def get(self):
        return CrimeModel.query.all()

    @marshal_with(crimesFields)
    def post(self):
        args = chicago_crime_data_args.parse_args()
        chicago_crime_data = CrimeModel(
            case_number = args["case_number"],
            date = normalize_datetime_value(args["date"]),
            block = args["block"],
            iucr_code = args["iucr_code"],
            primary_type = args["primary_type"],
            description = args["description"],
            location_desc = args["location_desc"],
            arrest = args["arrest"],
            domestic = args["domestic"],
            beat_num = args["beat_num"],
            district_code = args["district_code"],
            ward_no = args["ward_no"],
            community_code = args["community_code"],
            fbi_code = args["fbi_code"],
            x_coordinate = args["x_coordinate"],
            y_coordinate = args["y_coordinate"],
            year = args["year"],
            date_of_update = normalize_datetime_value(args["date_of_update"]),
            latitude = args["latitude"],
            longitude = args["longitude"],
            location = args["location"],
            Month = args["Month"],
            Day_of_week = args["Day_of_week"],
            Hour = args["Hour"]
        )

        db.session.add(chicago_crime_data)
        db.session.commit()
        
        return CrimeModel.query.all()
class Crime(Resource):
    @marshal_with(crimesFields)
    def get(self, id):
        crime = CrimeModel.query.filter_by(id = id).first()
        if not crime:
            abort(404, message = "Data Not Found")
        return crime

    @marshal_with(crimesFields)
    def patch(self, id):
        args = chicago_crime_data_args.parse_args()
        crime = CrimeModel.query.filter_by(id = id).first()
        if not crime:
            abort(404, message = "Data Not Found")
        crime.case_number = args["case_number"]
        crime.date = normalize_datetime_value(args["date"])
        crime.block = args["block"]
        crime.iucr_code = args["iucr_code"]
        crime.primary_type = args["primary_type"]
        crime.description = args["description"]
        crime.location_desc = args["location_desc"]
        crime.arrest = args["arrest"]
        crime.domestic = args["domestic"]
        crime.beat_num = args["beat_num"]
        crime.district_code = args["district_code"]
        crime.ward_no = args["ward_no"]
        crime.community_code = args["community_code"]
        crime.fbi_code = args["fbi_code"]
        crime.x_coordinate = args["x_coordinate"]
        crime.y_coordinate = args["y_coordinate"]
        crime.year = args["year"]
        crime.date_of_update = normalize_datetime_value(args["date_of_update"])
        crime.latitude = args["latitude"]
        crime.longitude = args["longitude"]
        crime.location = args["location"]
        crime.Month = args["Month"]
        crime.Day_of_week = args["Day_of_week"]
        crime.Hour = args["Hour"]

        db.session.commit()
        return crime

    @marshal_with(crimesFields)
    def delete(self, id):
        crime = CrimeModel.query.filter_by(id = id).first()
        if not crime:
            abort(404, message = "Data Not Found")
        db.session.delete(crime)
        db.session.commit()
        return {"Message": "Chicago Crime Data Deleted Successfully"}, 200


    
api.add_resource(Crimes, "/api/crimes")
api.add_resource(Crime, "/api/crime/<int:id>")


