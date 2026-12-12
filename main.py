from database import Database
from student_management_system import StudentManagementSystem
from gui import StudentManagementGUI


def main():
    db = Database()
    system = StudentManagementSystem(db)
    gui = StudentManagementGUI(system)
    try:
        gui.run()
    finally:
        db.close()


if __name__ == "__main__":
    main()
