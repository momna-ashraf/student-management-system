from database import Database
from student_management_system import StudentManagementSystem
from user_interface import UI
from gui import StudentManagementGUI


def main():
    db = Database()
    system = StudentManagementSystem(db)
    gui = StudentManagementGUI(system)
    gui.run()
    ui = UI(system)
    try:
        ui.run()
    finally:
        db.close()


if __name__ == "__main__":
    main()
