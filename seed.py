from faker import Faker
import random
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine
from conf.models import Student, Group, Teacher, Subject, Grade

engine = create_engine('postgresql://postgres:mysecretpassword@localhost:5432/postgres')
Session = sessionmaker(bind=engine)
session = Session()
fake = Faker()

def seed_data():
    # Створюємо групи
    groups = [Group(name=f"Group-{i}") for i in range(1, 4)]
    session.add_all(groups)

    # Викладачі
    teachers = [Teacher(fullname=fake.name()) for _ in range(5)]
    session.add_all(teachers)
    session.commit()

    # Предмети
    subjects_names = ['Math', 'Physics', 'History', 'Programming', 'Biology']
    subjects = [Subject(name=name, teacher=random.choice(teachers)) for name in subjects_names]
    session.add_all(subjects)

    # Студенти
    students = [Student(fullname=fake.name(), group=random.choice(groups)) for _ in range(40)]
    session.add_all(students)
    session.commit()

    # Оцінки
    for student in students:
        for _ in range(random.randint(10, 20)):
            grade = Grade(
                grade=random.randint(50, 100),
                grade_date=fake.date_this_year(),
                student=student,
                subject=random.choice(subjects)
            )
            session.add(grade)
    
    session.commit()

if __name__ == "__main__":
    seed_data()