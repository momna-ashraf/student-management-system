from student import Student


class StudentManagementSystem:
    def __init__(self, db):
        self.db = db

    def add_student(self, student):
        if self.find_student_by_id(student.id):
            return False

        added = self.db.add_student(
            student.id,
            student.name,
            student.age,
            student.department,
            student.marks
        )

        return added

    def view_students(self):
        students = self.db.get_all_students()
        return [Student(*student) for student in students]

    def search_student(self, search_value,search_type = "id"):
        students = self.db.search_students(search_value,search_type)
        return [Student(*student) for student in students]

    def update_student(self, student_id, field, new_value):
        return self.db.update_student(student_id, field, new_value)

    def delete_student(self, student_id):
        return self.db.delete_student(student_id)

    def find_student_by_id(self, student_id):
        students = self.db.search_students(student_id,"id")

        if not students:
            return None

        return Student(*students[0])


    def get_dashboard_statistics(self):
        students = self.view_students()

        total_students = len(students)


        if total_students == 0:
            return {
                "total_students": 0,
                "total_departments": 0,
                "average_marks": 0,
                "pass_rate": 0,
                "passed_students": 0,
                "failed_students": 0,
                "highest_marks": None,
                "lowest_marks": None
            }

        marks = [student.marks for student in students]

        passed_students = sum(1 for mark in marks if mark >= 50)
        failed_students = total_students - passed_students

        total_departments = len({
            student.department for student in students
        })

        average_marks = sum(marks) / total_students
        pass_rate = (passed_students / total_students) * 100

        return {
            "total_students": total_students,
            "total_departments": total_departments,
            "average_marks": round(average_marks, 2),
            "pass_rate": round(pass_rate, 2),
            "passed_students": passed_students,
            "failed_students": failed_students,
            "highest_marks": max(marks),
            "lowest_marks": min(marks)
        }


