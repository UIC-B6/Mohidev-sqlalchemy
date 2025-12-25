# seed.py
import sys
from datetime import datetime, timedelta
from random import randint, choice, uniform
from typing import List

from sqlalchemy.orm import Session

# Faker kutubxonasini import qilamiz
from faker import Faker
import faker_commerce

# Database va modellarimizni import qilamiz
from app.database import SessionLocal, engine
from .models import *

# Faker ni sozlaymiz va commerce provider ni qo'shamiz
fake = Faker()
fake.add_provider(faker_commerce.Provider)


def create_countries(db: Session, count: int = 50) -> List[Country]:
    """Mamlakatlar yaratish"""
    print("Mamlakatlar yaratilmoqda...")
    countries = []
    for _ in range(count):
        country = Country(name=fake.country(), code=fake.country_code())
        countries.append(country)
        db.add(country)

    db.commit()
    return countries


def create_regions(
    db: Session, countries: List[Country], count: int = 50
) -> List[Region]:
    """Viloyatlar yaratish"""
    print("Viloyatlar yaratilmoqda...")
    regions = []
    for _ in range(count):
        region = Region(name=fake.state(), country_id=choice(countries).id)
        regions.append(region)
        db.add(region)

    db.commit()
    return regions


def create_media(db: Session, count: int = 50) -> List[Media]:
    """Media fayllar yaratish"""
    print("Media fayllar yaratilmoqda...")
    media_list = []
    for _ in range(count):
        media = Media(file=fake.file_name(category="image"))
        media_list.append(media)
        db.add(media)

    db.commit()
    return media_list


def create_users(
    db: Session,
    countries: List[Country],
    regions: List[Region],
    media_list: List[Media],
    count: int = 50,
) -> List[User]:
    """Foydalanuvchilar yaratish"""
    print("Foydalanuvchilar yaratilmoqda...")
    users = []

    for _ in range(count):
        # Foydalanuvchi yaratish
        user = User(
            phone=fake.phone_number(),
            password=fake.password(),
            first_name=fake.first_name(),
            last_name=fake.last_name(),
            avatar_id=choice(media_list).id
            if media_list and randint(0, 3) > 0
            else None,
            bio=fake.text(max_nb_chars=200),
            age=randint(18, 70),
            gender=choice(["Male", "Female", "Other"]),
            country_id=choice(countries).id if countries else None,
            region_id=choice(regions).id if regions else None,
            is_deleted=fake.boolean(chance_of_getting_true=5),
            is_staff=fake.boolean(chance_of_getting_true=10),
            is_superuser=fake.boolean(chance_of_getting_true=5),
            last_login=fake.date_time_between(start_date="-1y", end_date="now"),
        )
        users.append(user)
        db.add(user)

    db.commit()
    return users


def create_educations(db: Session, count: int = 50) -> List[Education]:
    """Ta'lim muassasalari yaratish"""
    print("Ta'lim muassasalari yaratilmoqda...")
    educations = []

    education_types = ["University", "College", "School", "Institute", "Academy"]

    for _ in range(count):
        education = Education(
            name=fake.company() + " " + choice(["University", "College", "School"]),
            type=choice(education_types),
            website_url=fake.url(),
        )
        educations.append(education)
        db.add(education)

    db.commit()
    return educations


def create_user_educations(
    db: Session, users: List[User], educations: List[Education], count: int = 50
) -> List[UserEducation]:
    """Foydalanuvchi ta'limlari yaratish"""
    print("Foydalanuvchi ta'limlari yaratilmoqda...")
    user_educations = []

    for _ in range(min(count, len(users) * 2)):
        user = choice(users)
        start_date = fake.date_time_between(start_date="-10y", end_date="-1y")

        education = UserEducation(
            user_id=user.id,
            education_id=choice(educations).id,
            field=fake.job(),
            start_date=start_date,
            end_date=start_date + timedelta(days=randint(365, 1460))
            if randint(0, 1)
            else None,
        )
        user_educations.append(education)
        db.add(education)

    db.commit()
    return user_educations


def create_user_experiences(
    db: Session, users: List[User], count: int = 50
) -> List[UserExperience]:
    """Foydalanuvchi tajribalari yaratish"""
    print("Foydalanuvchi tajribalari yaratilmoqda...")
    experiences = []

    for _ in range(min(count, len(users) * 3)):
        user = choice(users)
        start_date = fake.date_time_between(start_date="-15y", end_date="-1y")

        experience = UserExperience(
            user_id=user.id,
            name=fake.company(),
            position=fake.job(),
            website_url=fake.url(),
            skills={"skills": [fake.word() for _ in range(randint(3, 8))]},
            start_date=start_date,
            end_date=start_date + timedelta(days=randint(180, 1825))
            if randint(0, 1)
            else None,
        )
        experiences.append(experience)
        db.add(experience)

    db.commit()
    return experiences


def create_authors(
    db: Session, media_list: List[Media], count: int = 50
) -> List[Author]:
    """Kurs mualliflari yaratish"""
    print("Mualliflar yaratilmoqda...")
    authors = []

    for _ in range(count):
        author = Author(
            first_name=fake.first_name(),
            last_name=fake.last_name(),
            description=fake.text(max_nb_chars=80),
            avatar_id=choice(media_list).id
            if media_list and randint(0, 3) > 0
            else None,
            experience_years=randint(1, 30),
        )
        authors.append(author)
        db.add(author)

    db.commit()
    return authors


def create_categories(db: Session, count: int = 50) -> List[Category]:
    """Kategoriyalar yaratish"""
    print("Kategoriyalar yaratilmoqda...")
    categories = []

    category_names = [
        "Programming",
        "Design",
        "Business",
        "Marketing",
        "Data Science",
        "AI/ML",
        "DevOps",
        "Mobile Development",
        "Web Development",
        "Cloud",
    ]

    for _ in range(min(count, len(category_names))):
        category = Category(
            name=choice(category_names) + " " + fake.word()
            if randint(0, 1)
            else fake.word()
        )
        categories.append(category)
        db.add(category)

    db.commit()
    return categories


def create_tags(db: Session, count: int = 50) -> List[Tag]:
    """Teglar yaratish"""
    print("Teglar yaratilmoqda...")
    tags = []

    tech_tags = [
        "Python",
        "Django",
        "FastAPI",
        "React",
        "Vue",
        "JavaScript",
        "Docker",
        "Kubernetes",
        "AWS",
        "Azure",
        "SQL",
        "NoSQL",
    ]

    for _ in range(min(count, len(tech_tags))):
        tag = Tag(name=choice(tech_tags))
        tags.append(tag)
        db.add(tag)

    db.commit()
    return tags


def create_courses(
    db: Session,
    authors: List[Author],
    media_list: List[Media],
    categories: List[Category],
    count: int = 50,
) -> List[Course]:
    """Kurslar yaratish"""
    print("Kurslar yaratilmoqda...")
    courses = []

    for _ in range(count):
        course = Course(
            author_id=choice(authors).id,
            banner_id=choice(media_list).id if media_list else None,
            name=fake.ecommerce_name(),
            description=fake.text(max_nb_chars=80),
            category_id=choice(categories).id if categories else None,
            reward_stars=randint(10, 100),
            is_published=fake.boolean(chance_of_getting_true=80),
        )
        courses.append(course)
        db.add(course)

    db.commit()
    return courses


def create_course_tags(
    db: Session, courses: List[Course], tags: List[Tag], count: int = 100
) -> List[CourseTag]:
    """Kurs teglari yaratish"""
    print("Kurs teglari yaratilmoqda...")
    course_tags = []

    added_pairs = set()  # Takrorlanishning oldini olish

    for _ in range(count):
        course = choice(courses)
        tag = choice(tags)

        pair = (course.id, tag.id)
        if pair not in added_pairs:
            course_tag = CourseTag(course_id=course.id, tag_id=tag.id)
            course_tags.append(course_tag)
            db.add(course_tag)
            added_pairs.add(pair)

    db.commit()
    return course_tags


def create_enrollments(
    db: Session, users: List[User], courses: List[Course], count: int = 100
) -> List[Enrollment]:
    """Yozilishlar (enrollments) yaratish"""
    print("Yozilishlar yaratilmoqda...")
    enrollments = []

    added_pairs = set()

    for _ in range(count):
        user = choice(users)
        course = choice(courses)

        pair = (user.id, course.id)
        if pair not in added_pairs:
            start_date = fake.date_time_between(start_date="-6m", end_date="now")

            enrollment = Enrollment(
                user_id=user.id,
                course_id=course.id,
                start_date=start_date,
                end_date=start_date + timedelta(days=randint(30, 180))
                if randint(0, 1)
                else None,
            )
            enrollments.append(enrollment)
            db.add(enrollment)
            added_pairs.add(pair)

    db.commit()
    return enrollments


def create_modules(
    db: Session, courses: List[Course], count: int = 100
) -> List[Module]:
    """Modullar yaratish"""
    print("Modullar yaratilmoqda...")
    modules = []

    for course in courses[: min(len(courses), count // 3)]:
        module_count = randint(3, 8)
        for i in range(module_count):
            module = Module(
                course_id=course.id,
                name=f"Module {i + 1}: " + fake.sentence(nb_words=3),
                sort_order=i + 1,
            )
            modules.append(module)
            db.add(module)

    db.commit()
    return modules


def create_lessons(
    db: Session, modules: List[Module], media_list: List[Media], count: int = 200
) -> List[Lesson]:
    """Darslar yaratish"""
    print("Darslar yaratilmoqda...")
    lessons = []

    lesson_types = ["video", "text", "quiz", "homework", "live"]

    for module in modules[: min(len(modules), count // 5)]:
        lesson_count = randint(5, 15)
        for i in range(lesson_count):
            lesson = Lesson(
                module_id=module.id,
                video_id=choice(media_list).id
                if media_list and randint(0, 2) > 0
                else None,
                name=f"Lesson {i + 1}: " + fake.sentence(nb_words=4),
                description=fake.text(max_nb_chars=200),
                current_rating=round(uniform(3.0, 5.0), 1),
                type=choice(lesson_types),
                max_attempt_count=randint(1, 5),
                attempt_interval_hours=randint(1, 72),
                sort_order=i + 1,
            )
            lessons.append(lesson)
            db.add(lesson)

    db.commit()
    return lessons


def create_lesson_questions(
    db: Session, lessons: List[Lesson], users: List[User], count: int = 100
) -> List[LessonQuestion]:
    """Dars savollari yaratish"""
    print("Dars savollari yaratilmoqda...")
    questions = []

    for _ in range(count):
        lesson = choice(lessons)
        user = choice(users)

        # 100 belgidan oshmasligi uchun limit qo'yish
        question_text = fake.sentence(nb_words=randint(5, 10))[:95] + "?"

        question = LessonQuestion(
            lesson_id=lesson.id, user_id=user.id, text=question_text
        )
        questions.append(question)
        db.add(question)

    db.commit()
    return questions


def create_lesson_answers(
    db: Session, questions: List[LessonQuestion], count: int = 150
) -> List[LessonAnswer]:
    """Dars javoblari yaratish"""
    print("Dars javoblari yaratilmoqda...")
    answers = []

    for _ in range(count):
        question = choice(questions)

        # 100 belgidan oshmasligi uchun limit qo'yish
        answer_text = fake.text(max_nb_chars=95)[:95]

        answer = LessonAnswer(
            lesson_id=question.lesson_id,
            user_id=question.user_id
            if randint(0, 1)
            else choice([q.user_id for q in questions]),
            question_id=question.id,
            text=answer_text,
            is_deleted=fake.boolean(chance_of_getting_true=10),
        )
        answers.append(answer)
        db.add(answer)

    db.commit()
    return answers


def create_notifications(
    db: Session,
    users: List[User],
    courses: List[Course],
    modules: List[Module],
    categories: List[Category],
    media_list: List[Media],
    count: int = 50,
) -> List[Notification]:
    """Bildirishnomalar yaratish"""
    print("Bildirishnomalar yaratilmoqda...")
    notifications = []

    for _ in range(count):
        # 100 belgidan oshmasligi uchun limit qo'yish
        title = fake.sentence(nb_words=4)[:95]
        message = fake.text(max_nb_chars=95)[:95]

        notification = Notification(
            user_id=choice(users).id if randint(0, 3) > 0 else None,
            course_id=choice(courses).id if randint(0, 2) > 0 else None,
            module_id=choice(modules).id if randint(0, 3) > 0 else None,
            category_id=choice(categories).id if randint(0, 4) > 0 else None,
            title=title,
            message=message,
            is_sent_to_all=fake.boolean(chance_of_getting_true=20),
            image_id=choice(media_list).id
            if media_list and randint(0, 3) > 0
            else None,
        )
        notifications.append(notification)
        db.add(notification)

    db.commit()
    return notifications


def create_user_homework_attempts(
    db: Session,
    lessons: List[Lesson],
    users: List[User],
    media_list: List[Media],
    count: int = 80,
) -> List[UserHomeworkAttempt]:
    """Uy vazifasi topshiriqlari yaratish"""
    print("Uy vazifalari yaratilmoqda...")
    homework_attempts = []

    for _ in range(count):
        lesson = choice(lessons)
        user = choice(users)

        # 100 belgidan oshmasligi uchun limit qo'yish
        title = fake.sentence(nb_words=3)[:95]
        description = fake.text(max_nb_chars=95)[:95]

        attempt = UserHomeworkAttempt(
            lesson_id=lesson.id,
            user_id=user.id,
            workfile_id=choice(media_list).id,
            title=title,
            description=description,
        )
        homework_attempts.append(attempt)
        db.add(attempt)

    db.commit()
    return homework_attempts


def create_lesson_resources(
    db: Session, lessons: List[Lesson], media_list: List[Media], count: int = 100
) -> List[LessonResource]:
    """Dars resurslari yaratish"""
    print("Dars resurslari yaratilmoqda...")
    resources = []

    for _ in range(count):
        lesson = choice(lessons)

        # 100 belgidan oshmasligi uchun limit qo'yish
        caption = fake.sentence(nb_words=randint(3, 6))[:95]

        resource = LessonResource(
            lesson_id=lesson.id, resource_id=choice(media_list).id, caption=caption
        )
        resources.append(resource)
        db.add(resource)

    db.commit()
    return resources


def create_lesson_rates(
    db: Session, lessons: List[Lesson], users: List[User], count: int = 150
) -> List[LessonRate]:
    """Dars reytinglari yaratish"""
    print("Dars reytinglari yaratilmoqda...")
    rates = []

    added_pairs = set()

    for _ in range(count):
        lesson = choice(lessons)
        user = choice(users)

        pair = (lesson.id, user.id)
        if pair not in added_pairs:
            # 100 belgidan oshmasligi uchun limit qo'yish
            comment = fake.text(max_nb_chars=95)[:95] if randint(0, 1) else None

            rate = LessonRate(
                lesson_id=lesson.id,
                user_id=user.id,
                star_count=randint(1, 5),
                comment=comment,
            )
            rates.append(rate)
            db.add(rate)
            added_pairs.add(pair)

    db.commit()
    return rates


# def create_lesson_questions(db: Session, lessons: List[Lesson], users: List[User], count: int = 100) -> List[LessonQuestion]:
#     """Dars savollari yaratish"""
#     print("Dars savollari yaratilmoqda...")
#     questions = []

#     for _ in range(count):
#         lesson = choice(lessons)
#         user = choice(users)

#         question = LessonQuestion(
#             lesson_id=lesson.id,
#             user_id=user.id,
#             text=fake.sentence(nb_words=randint(5, 15)) + "?"
#         )
#         questions.append(question)
#         db.add(question)

#     db.commit()
#     return questions

# def create_lesson_resources(db: Session, lessons: List[Lesson], media_list: List[Media], count: int = 100) -> List[LessonResource]:
#     """Dars resurslari yaratish"""
#     print("Dars resurslari yaratilmoqda...")
#     resources = []

#     for _ in range(count):
#         lesson = choice(lessons)

#         resource = LessonResource(
#             lesson_id=lesson.id,
#             resource_id=choice(media_list).id,
#             caption=fake.sentence(nb_words=randint(3, 6))
#         )
#         resources.append(resource)
#         db.add(resource)

#     db.commit()
#     return resources

# def create_lesson_rates(db: Session, lessons: List[Lesson], users: List[User], count: int = 150) -> List[LessonRate]:
#     """Dars reytinglari yaratish"""
#     print("Dars reytinglari yaratilmoqda...")
#     rates = []

#     added_pairs = set()

#     for _ in range(count):
#         lesson = choice(lessons)
#         user = choice(users)

#         pair = (lesson.id, user.id)
#         if pair not in added_pairs:
#             rate = LessonRate(
#                 lesson_id=lesson.id,
#                 user_id=user.id,
#                 star_count=randint(1, 5),
#                 comment=fake.text(max_nb_chars=80) if randint(0, 1) else None
#             )
#             rates.append(rate)
#             db.add(rate)
#             added_pairs.add(pair)

#     db.commit()
#     return rates

# def create_lesson_answers(db: Session, questions: List[LessonQuestion], count: int = 150) -> List[LessonAnswer]:
#     """Dars javoblari yaratish"""
#     print("Dars javoblari yaratilmoqda...")
#     answers = []

#     for _ in range(count):
#         question = choice(questions)

#         answer = LessonAnswer(
#             lesson_id=question.lesson_id,
#             user_id=question.user_id if randint(0, 1) else choice([q.user_id for q in questions]),
#             question_id=question.id,
#             text=fake.text(max_nb_chars=100),
#             is_deleted=fake.boolean(chance_of_getting_true=10)
#         )
#         answers.append(answer)
#         db.add(answer)

#     db.commit()
#     return answers

# def create_user_homework_attempts(db: Session, lessons: List[Lesson], users: List[User], media_list: List[Media], count: int = 80) -> List[UserHomeworkAttempt]:
#     """Uy vazifasi topshiriqlari yaratish"""
#     print("Uy vazifalari yaratilmoqda...")
#     homework_attempts = []

#     for _ in range(count):
#         lesson = choice(lessons)
#         user = choice(users)

#         attempt = UserHomeworkAttempt(
#             lesson_id=lesson.id,
#             user_id=user.id,
#             workfile_id=choice(media_list).id,
#             title=fake.sentence(nb_words=3),
#             description=fake.text(max_nb_chars=80)
#         )
#         homework_attempts.append(attempt)
#         db.add(attempt)

#     db.commit()
#     return homework_attempts

# def create_notifications(db: Session, users: List[User], courses: List[Course], modules: List[Module], categories: List[Category], media_list: List[Media], count: int = 50) -> List[Notification]:
#     """Bildirishnomalar yaratish"""
#     print("Bildirishnomalar yaratilmoqda...")
#     notifications = []

#     for _ in range(count):
#         notification = Notification(
#             user_id=choice(users).id if randint(0, 3) > 0 else None,
#             course_id=choice(courses).id if randint(0, 2) > 0 else None,
#             module_id=choice(modules).id if randint(0, 3) > 0 else None,
#             category_id=choice(categories).id if randint(0, 4) > 0 else None,
#             title=fake.sentence(nb_words=4),
#             message=fake.text(max_nb_chars=80),
#             is_sent_to_all=fake.boolean(chance_of_getting_true=20),
#             image_id=choice(media_list).id if media_list and randint(0, 3) > 0 else None
#         )
#         notifications.append(notification)
#         db.add(notification)

#     db.commit()
#     return notifications


def create_user_certificates(
    db: Session,
    users: List[User],
    courses: List[Course],
    media_list: List[Media],
    count: int = 50,
) -> List[UserCertificate]:
    """Foydalanuvchi sertifikatlari yaratish"""
    print("Foydalanuvchi sertifikatlari yaratilmoqda...")
    certificates = []

    for _ in range(count):
        user = choice(users)
        course = choice(courses)

        certificate = UserCertificate(
            user_id=user.id,
            course_id=course.id,
            attachment_id=choice(media_list).id,
            name=fake.sentence(nb_words=3),
        )
        certificates.append(certificate)
        db.add(certificate)

    db.commit()
    return certificates


def main():
    """Asosiy ma'lumotlarni yaratish funksiyasi"""
    print("Ma'lumotlar yaratish boshlandi...")

    # Database session yaratish
    db = SessionLocal()

    try:
        # Barcha jadvallarni tozalash (agar kerak bo'lsa)
        # Ehtiyot bo'ling, bu mavjud ma'lumotlarni o'chiradi!
        # Base.metadata.drop_all(bind=engine)
        # Base.metadata.create_all(bind=engine)

        # Ma'lumotlarni yaratish
        countries = create_countries(db, 50)
        regions = create_regions(db, countries, 50)
        media_list = create_media(db, 100)  # Ko'proq media kerak bo'ladi
        users = create_users(db, countries, regions, media_list, 50)
        educations = create_educations(db, 50)
        create_user_educations(db, users, educations, 100)
        create_user_experiences(db, users, 100)
        authors = create_authors(db, media_list, 30)
        categories = create_categories(db, 20)
        tags = create_tags(db, 20)
        courses = create_courses(db, authors, media_list, categories, 50)
        create_course_tags(db, courses, tags, 100)
        create_enrollments(db, users, courses, 150)
        modules = create_modules(db, courses, 100)
        lessons = create_lessons(db, modules, media_list, 200)
        questions = create_lesson_questions(db, lessons, users, 100)
        create_lesson_resources(db, lessons, media_list, 100)
        create_lesson_rates(db, lessons, users, 150)
        create_lesson_answers(db, questions, 150)
        create_user_homework_attempts(db, lessons, users, media_list, 80)
        create_notifications(db, users, courses, modules, categories, media_list, 50)
        create_user_certificates(db, users, courses, media_list, 50)

        print("\n✅ Barcha ma'lumotlar muvaffaqiyatli yaratildi!")
        print(f"  - Foydalanuvchilar: {len(users)}")
        print(f"  - Kurslar: {len(courses)}")
        print(f"  - Darslar: {len(lessons)}")
        print(f"  - Mualliflar: {len(authors)}")
        print(f"  - Media fayllar: {len(media_list)}")

    except Exception as e:
        db.rollback()
        print(f"❌ Xatolik yuz berdi: {e}")
        raise
    finally:
        db.close()


if __name__ == "__main__":
    main()
