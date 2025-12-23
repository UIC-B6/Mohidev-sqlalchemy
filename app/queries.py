from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models import *



session = SessionLocal()

# Barcha userlarni country va region nomlari bilan chiqarish

def get_users_with_location():
    stmt = (
        select(
            User.id,
            User.first_name,
            User.last_name,
            Country.name.label("country_name"),
            Region.name.label("region_name"),
        )
        .join(Country, User.country_id == Country.id)
        .join(Region, User.region_id == Region.id)
    )
    results = session.execute(stmt).all()
    for row in results:
        print(
            f"User ID: {row.id}, Name: {row.first_name} {row.last_name}, "
            f"Country: {row.country_name}, Region: {row.region_name}"
        )
        
get_users_with_location()
        