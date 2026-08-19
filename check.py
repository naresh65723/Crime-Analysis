from app import app
from models import CrimeModel, IucrModel, BeatModel, WardModel, CommunityModel, DistrictModel 


with app.app_context():

    output = CrimeModel.query.count()
    print("Total rows:", output)
    rows = CrimeModel.query.limit(10).all()
    for row in rows:
        print(row.case_number, row.primary_type, row.location)

    output_c = CommunityModel.query.count()
    print("Total rows:", output_c)
    rows_c = CommunityModel.query.limit(10).all()
    for row in rows_c:
        print(row.community_code, row.community_name, row.population)
        
    output_w = WardModel.query.count()
    print("Total rows:", output_w)
    rows_w = WardModel.query.limit(10).all()
    for row in rows_w:
        print(row.ward_no, row.city_hall_address)

    output_p = BeatModel.query.count()
    print("Total rows:", output_p)
    rows_p = BeatModel.query.limit(10).all()
    for row in rows_p:
        print(row.beat, row.sector)

    output_d = DistrictModel.query.count()
    print("Total rows:", output_d)
    rows_d = DistrictModel.query.limit(10).all()
    for row in rows_d:
        print(row.district_name, row.zip)

    output_i = IucrModel.query.count()
    print("Total rows:", output_i)
    rows_i = IucrModel.query.limit(10).all()
    for row in rows_i:
        print(row.index_code, row.description)

