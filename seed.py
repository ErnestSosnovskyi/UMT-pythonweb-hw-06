import random
from datetime import datetime, timedelta
from faker import Faker
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Base, Group, Student, Teacher, Subject, Grade

DATABASE_URL = "postgresql+psycopg2://postgres:mysecretpassword@localhost:5432/postgres"
engine = create_engine(DATABASE_URL)
Session = sessionmaker(bind=engine)
session = Session()

fake = Faker()

def seed_db():
    groups = [Group(name=f"Group {fake.bothify(text='??-##').upper()}") for _ in range(3)]
    session.add_all(groups)

    teachers = [Teacher(fullname=fake.name()) for _ in range(random.randint(3, 5))]
    session.add_all(teachers)
    session.flush()

    subject_names = ["Math", "Physics", "Chemistry", "History", "Literature", "Programming", "Biology"]
    subjects = []
    for name in subject_names:
        subjects.append(Subject(name=name, teacher_id=random.choice(teachers).id))
    session.add_all(subjects)
    session.flush()

    students = []
    for _ in range(random.randint(30, 50)):
        student = Student(fullname=fake.name(), group_id=random.choice(groups).id)
        students.append(student)
    session.add_all(students)
    session.flush()

    for student in students:
        for _ in range(random.randint(10, 20)):
            subject = random.choice(subjects)
            # Випадкова дата за останній рік
            date_received = datetime.now() - timedelta(days=random.randint(1, 365))
            grade = Grade(
                student_id=student.id,
                subject_id=subject.id,
                grade=random.randint(60, 100),
                date_received=date_received
            )
            session.add(grade)
            
    session.commit()
    print("Database seeded successfully!")

if __name__ == "__main__":
    seed_db()