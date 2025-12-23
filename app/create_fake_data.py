from faker import Faker
import random

from sqlalchemy.orm import Session

from app.database import SessionLocal, engine
from app.models import User, Country, Region

fake = Faker()


def seed_countries(session: Session, count: int = 12):
    countries = []
    for _ in range(count):
        country = Country(
            name=fake.country(),
            code=fake.country_code()
        )
        session.add(country)
        countries.append(country)
    session.commit()
    return countries


def seed_regions(session: Session, countries, total_regions: int = 50):
    regions = []
    # Har bir country ga taxminan teng bo'linadi
    regions_per_country = total_regions // len(countries)
    extra = total_regions % len(countries)

    for i, country in enumerate(countries):
        count = regions_per_country + (1 if i < extra else 0)
        for _ in range(count):
            region = Region(
                name=fake.city(),
                country_id=country.id
            )
            session.add(region)
            regions.append(region)
    session.commit()
    return regions


def seed_users(session: Session, countries, regions, count: int = 100):
    for _ in range(count):
        country = random.choice(countries)
        region = random.choice(
            [r for r in regions if r.country_id == country.id]
        )

        user = User(
            phone=fake.phone_number(),
            password=fake.password(length=10),
            first_name=fake.first_name(),
            last_name=fake.last_name(),
            bio=fake.text(max_nb_chars=120),
            age=random.randint(18, 60),
            gender=random.choice(["male", "female"]),
            country_id=country.id,
            region_id=region.id,
            is_active=True,
            is_staff=False,
            is_superuser=False,
        )
        session.add(user)

    session.commit()


def run():
    session = SessionLocal()

    print("🌍 Seeding 12 countries...")
    countries = seed_countries(session, count=12)

    print("📍 Seeding 50 regions...")
    regions = seed_regions(session, countries, total_regions=50)

    print("👤 Seeding 100 users...")
    seed_users(session, countries, regions, count=100)

    session.close()
    print("✅ Ma'lumotlar muvaffaqiyatli qo‘shildi")


if __name__ == "__main__":
    run()
