from sqlalchemy import create_engine, func, desc, Numeric
from sqlalchemy.orm import sessionmaker
from models import Student, Group, Teacher, Subject, Grade

DATABASE_URL = "postgresql+psycopg2://postgres:mysecretpassword@localhost:5432/postgres"
engine = create_engine(DATABASE_URL)
Session = sessionmaker(bind=engine)
session = Session()

def select_1():
    """5 студентів із найбільшим середнім балом з усіх предметів."""
    return session.query(Student.fullname, func.round(func.avg(Grade.grade).cast(Numeric), 2).label('avg_grade'))\
        .join(Grade)\
        .group_by(Student.id)\
        .order_by(desc('avg_grade'))\
        .limit(5).all()

def select_2(subject_id):
    """Студент із найвищим середнім балом з певного предмета."""
    return session.query(Student.fullname, func.round(func.avg(Grade.grade).cast(Numeric), 2).label('avg_grade'))\
        .join(Grade)\
        .filter(Grade.subject_id == subject_id)\
        .group_by(Student.id)\
        .order_by(desc('avg_grade'))\
        .first()

def select_3(subject_id):
    """Середній бал у групах з певного предмета."""
    return session.query(Group.name, func.round(func.avg(Grade.grade).cast(Numeric), 2).label('avg_grade'))\
        .select_from(Group)\
        .join(Student).join(Grade)\
        .filter(Grade.subject_id == subject_id)\
        .group_by(Group.id).all()

def select_4():
    """Середній бал на потоці (по всій таблиці оцінок)."""
    return session.query(func.round(func.avg(Grade.grade).cast(Numeric), 2)).scalar()

def select_5(teacher_id):
    """Які курси читає певний викладач."""
    return session.query(Subject.name).filter(Subject.teacher_id == teacher_id).all()

def select_6(group_id):
    """Список студентів у певній групі."""
    return session.query(Student.fullname).filter(Student.group_id == group_id).all()

def select_7(group_id, subject_id):
    """Оцінки студентів у окремій групі з певного предмета."""
    return session.query(Student.fullname, Grade.grade, Grade.date_received)\
        .join(Grade)\
        .filter(Student.group_id == group_id, Grade.subject_id == subject_id).all()

def select_8(teacher_id):
    """Середній бал, який ставить певний викладач зі своїх предметів."""
    return session.query(func.round(func.avg(Grade.grade).cast(Numeric), 2))\
        .join(Subject)\
        .filter(Subject.teacher_id == teacher_id).scalar()

def select_9(student_id):
    """Список курсів, які відвідує певний студент."""
    return session.query(Subject.name)\
        .join(Grade)\
        .filter(Grade.student_id == student_id)\
        .distinct().all()

def select_10(student_id, teacher_id):
    """Список курсів, які певному студенту читає певний викладач."""
    return session.query(Subject.name)\
        .join(Grade)\
        .filter(Grade.student_id == student_id, Subject.teacher_id == teacher_id)\
        .distinct().all()

def select_11(student_id, teacher_id):
    """Середній бал, який певний викладач ставить певному студенту."""
    return session.query(func.round(func.avg(Grade.grade).cast(Numeric), 2))\
        .join(Subject)\
        .filter(Grade.student_id == student_id, Subject.teacher_id == teacher_id).scalar()

def select_12(group_id, subject_id):
    """Оцінки студентів у певній групі з певного предмета на останньому занятті."""
    # Субзапит для знаходження дати останнього заняття з цього предмета для цієї групи
    subquery = session.query(func.max(Grade.date_received))\
        .join(Student)\
        .filter(Student.group_id == group_id, Grade.subject_id == subject_id)\
        .scalar_subquery()
        
    return session.query(Student.fullname, Grade.grade, Grade.date_received)\
        .join(Grade)\
        .filter(Student.group_id == group_id, Grade.subject_id == subject_id, Grade.date_received == subquery)\
        .all()

if __name__ == "__main__":
    print("-" * 50)
    print("ТЕСТУВАННЯ ЗАПИТІВ SQLAlchemy:")
    print("-" * 50)

    # Тест 1: Топ 5 студентів
    print("\n1. Топ-5 студентів із найвищим середнім балом:")
    top_students = select_1()
    for student in top_students:
        print(f"Студент: {student[0]}, Середній бал: {student[1]}")

    # Тест 2: Середній бал на потоці
    print("\n2. Загальний середній бал по всій базі:")
    total_avg = select_4()
    print(f"Потік вчиться на середній бал: {total_avg}")

    # Тест 3: Список студентів у групі №1
    print("\n3. Список студентів у групі з ID 1:")
    group_students = select_6(1)
    for row in group_students[:5]:  # покажемо перших 5 для прикладу
        print(f" - {row[0]}")
    print("...")