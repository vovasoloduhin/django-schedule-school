from django.core.management.base import BaseCommand
from datetime import datetime

from school.models import Subject, Teacher, SchoolClass, Student, Schedule, Grade

class Command(BaseCommand):

    def handle(self, *args, **options):

        while True:
            print("1. Додати предмет")
            print("2. Додати вчителя")
            print("3. Додати клас")
            print("4. Додати учня")
            print("5. Додати заняття в розклад")
            print("6. Додати оцінку")
            print("0. Вийти")

            choice = input("Виберіть дію: ")

            if choice == "1":
                self.add_subject()

            elif choice == "2":
                self.add_teacher()

            elif choice == "3":
                self.add_class()

            elif choice == "4":
                self.add_subject()

            elif choice == "5":
                self.add_schedule()

            elif choice == "6":
                self.add_grade()

            elif choice == "0":
                print("До побачення!")
                break

            else:
                print("Невірно")

    def add_subject(self):
        name = input("Назва предмету: ")
        description = input("Опис предмету: ")

        if Subject.objects.filter(name=name).exists():
            print("Такий предмет вже існує")
            return

        Subject.objects.create(name=name, description=description)
        print("Предмет додано")

    def add_teacher(self):
        first_name = input("Імя вчителя: ")
        last_name = input("Прізвище вчителя: ")
        subject_name = input("Назва предмету: ")

        try:
            subject = Subject.objects.get(name=subject_name)
        except Subject.DoesNotExist:
            print("Такого предмету не існує")
            print("Спочатку додайте предмет")
            return

        Teacher.objects.create(first_name=first_name, last_name=last_name, subject=subject)
        print("Вчителя додано")

    def add_class(self):
        name = input("Назва класу: ")
        study_year = input("Рік навчання: ")

        if SchoolClass.objects.filter(name=name).exists():
            print("Такий клас вже існує")
            return

        try:
            study_year = int(study_year)
        except ValueError:
            print("Рік навчання має бути числом")
            return

        SchoolClass.objects.create(name=name, study_year=study_year)
        print("Клас додано")

    def add_student(self):
        first_name = input("Імя учня: ")
        last_name = input("Прізвище учня: ")
        class_name = input("Назва класу: ")

        try:
            school_class = SchoolClass.objects.get(name=class_name)
        except SchoolClass.DoesNotExist:
            print("Такого класу не має")
            print("Спочатку додайте клас")
            return

        Student.objects.create(first_name=first_name, last_name=last_name, school_class=school_class)
        print("Учня додано")

    def add_schedule(self):
        print("Дні тижня: ")
        print("1. Понеділок")
        print("2. Вівторок")
        print("3. Середа")
        print("4. Четверг")
        print("5. Пятниця")

        day_choice = input("Виберіть день: ")

        days = {
            "1": "Monday",
            "2": "Tuesday",
            "3": "Wednesday",
            "4": "Thursday",
            "5": "Friday"
        }

        if day_choice not in days:
            print("Невірний день")
            return

        day = days[day_choice]

        start_time = input("Година початку занять")

        try:
            start_time = datetime.strptime(start_time, "%H:%M").time()
        except ValueError:
            print("Неправильний формат часу")
            print("Використовуйте формат 08:30")
            return

        subject_name = input("Назва предмету: ")
        class_name = input("Назва класу: ")
        teacher_last_name = input("Прізвище вчителя: ")

        try:
            subject = Subject.objects.get(name=subject_name)
        except Subject.DoesNotExist:
            print("Такого предмета немає")
            return

        try:
            school_class = SchoolClass.objects.get(name=class_name)
        except SchoolClass.DoesNotExist:
            print("Такого класу немає")
            return

        try:
            teacher = Teacher.objects.get(name=teacher_last_name)
        except Teacher.DoesNotExist:
            print("Такого вчителя не має")
            return

        if teacher.subject != subject:
            print("Цей вчитель не викладає цей предмет")
            return

        Schedule.objects.create(day=day, start_time=start_time, subject=subject, school_class=school_class,teacher=teacher,)
        print("Заняття додано в розклад")

    def add_grade(self):
        student_first_name = input("Імя учня: ")
        student_last_name = input("Прізвище учня: ")

        subject_name = input("Назва предмету: ")
        grade_value = input("Оцінка: ")
        date_value = input("Дата приклад -> (2026-08-21: ")

        try:
            student = Student.objects.get(first_name=student_first_name, last_name=student_last_name)
        except Student.DoesNotExist:
            print("Такого учня немає")
            return

        try:
            subject = Subject.objects.get(name=subject_name)
        except Subject.DoesNotExist:
            print("Такого предмету немає")
            return

        try:
            grade_value = int(grade_value)
        except ValueError:
            print("Оцінка має бути цифрою")
            return

        if grade_value < 1 or grade_value > 12:
            print("Оцінка має бути від 1 до 12")
            return

        try:
            date_value = datetime.strptime(date_value, "%Y-%m-%d").time()
        except ValueError:
            print("Неправильний формат дати")
            print("Використовуйте формат: 2026-08-21")
            return

        Grade.objects.create(student=student, subject=subject, grade=grade_value, date=date_value)
        print("Оцінку додано")