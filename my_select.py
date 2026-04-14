from sqlalchemy import func, desc
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine
from conf.models import Student, Grade, Subject, Teacher, Group
from pprint import pprint

engine = create_engine('postgresql://postgres:mysecretpassword@localhost:5432/postgres')
Session = sessionmaker(bind=engine)
session = Session()

def select_1():
    """5 студентів із найбільшим середнім балом з усіх предметів."""
    return session.query(Student.fullname, func.round(func.avg(Grade.grade), 2).label('avg_grade'))\
        .select_from(Grade).join(Student).group_by(Student.id).order_by(desc('avg_grade')).limit(5).all()

def select_2(subject_name):
    """Студент із найвищим середнім балом з певного предмета."""
    return session.query(Student.fullname, func.round(func.avg(Grade.grade), 2).label('avg_grade'))\
        .select_from(Grade).join(Student).join(Subject).filter(Subject.name == subject_name)\
        .group_by(Student.id).order_by(desc('avg_grade')).first()

def select_3(subject_name):
    """Середній бал у групах з певного предмета."""
    return session.query(Group.name, func.round(func.avg(Grade.grade), 2))\
        .select_from(Grade).join(Student).join(Group).join(Subject)\
        .filter(Subject.name == subject_name).group_by(Group.id).all()

def select_4():
    """Середній бал на потоці (по всій таблиці оцінок)."""
    return session.query(func.round(func.avg(Grade.grade), 2)).scalar()

def select_5(teacher_name):
    """Які курси читає певний викладач."""
    return session.query(Subject.name).join(Teacher).filter(Teacher.fullname == teacher_name).all()

def select_6(group_name):
    """Список студентів у певній групі."""
    return session.query(Student.fullname).join(Group).filter(Group.name == group_name).all()

def select_7(group_name, subject_name):
    """Оцінки студентів у окремій групі з певного предмета."""
    return session.query(Student.fullname, Grade.grade)\
        .select_from(Grade).join(Student).join(Group).join(Subject)\
        .filter(Group.name == group_name, Subject.name == subject_name).all()

def select_8(teacher_name):
    """Середній бал, який ставить певний викладач зі своїх предметів."""
    return session.query(func.round(func.avg(Grade.grade), 2))\
        .select_from(Grade).join(Subject).join(Teacher)\
        .filter(Teacher.fullname == teacher_name).scalar()

def select_9(student_name):
    """Список курсів, які відвідує певний студент."""
    return session.query(Subject.name).join(Grade).join(Student)\
        .filter(Student.fullname == student_name).distinct().all()

def select_10(student_name, teacher_name):
    """Список курсів, які студенту читає певний викладач."""
    return session.query(Subject.name).join(Grade).join(Student).join(Teacher)\
        .filter(Student.fullname == student_name, Teacher.fullname == teacher_name).distinct().all()


if __name__ == "__main__":
    # Дістаємо по одному об'єкту, щоб мати реальні імена для тестів
    student = session.query(Student).first()
    teacher = session.query(Teacher).first()
    subject = session.query(Subject).first()
    group = session.query(Group).first()

    if not student:
        print("База порожня! Спочатку запусти файл - seed.py")
    else:
        pprint(f"1. Top 5 students: {select_1()}")
        pprint(f"2. Best in {subject.name}: {select_2(subject.name)}")
        pprint(f"3. Avg in groups for {subject.name}: {select_3(subject.name)}")
        pprint(f"4. Overall avg: {select_4()}")
        pprint(f"5. Courses by {teacher.fullname}: {select_5(teacher.fullname)}")
        pprint(f"6. Students in {group.name}: {select_6(group.name)}")
        pprint(f"7. Grades in {group.name} for {subject.name}: {select_7(group.name, subject.name)}")
        pprint(f"8. Avg by {teacher.fullname}: {select_8(teacher.fullname)}")
        pprint(f"9. Courses for {student.fullname}: {select_9(student.fullname)}")
        pprint(f"10. Courses for {student.fullname} by {teacher.fullname}: {select_10(student.fullname, teacher.fullname)}")