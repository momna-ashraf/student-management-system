import tkinter as tk

class StudentManagementGUI():
    def __init__(self,system):
        self.system = system
        self.root = tk.Tk()
        self.root.geometry("1100x700")
        self.root.minsize(900,600)
        self.root.title("Student Management System")

        # Side Bar Frame
        self.side_bar_frame = tk.Frame(self.root,bg = "#172554",width= 275,height=700)
        self.side_bar_frame.pack(fill="y",expand=False,anchor="w",side="left")
        self.side_bar_frame.pack_propagate(False)

        self.side_bar_title = tk.Label(self.side_bar_frame,text="Student Management",bg="#172554",fg="#FFFFFF",font=("Arial",16,"bold"),justify="left",anchor="w",wraplength=180)
        self.side_bar_title.pack(padx=20, pady=25,fill= "x")

        # Main Frame
        self.main_frame = tk.Frame(self.root,bg = "#F1F5F9",width= 825,height=700)
        self.main_frame.pack(fill = "both",expand=True,anchor="e",side="left")

        # Dashboard page
        self.dashboard_page = tk.Frame(self.main_frame, bg="#F1F5F9")
        self.dashboard_page.place(relx=0, rely=0, relwidth=1, relheight=1)

        tk.Label(self.dashboard_page,text="Welcome to Student Management System",font=("Arial", 24, "bold"),bg="#F1F5F9").pack(pady=30)
        tk.Label(self.dashboard_page, text="Manage your student records efficiently", font=("Arial", 11),
                 bg="#F1F5F9").pack(pady=10)


        # Manage Page
        self.manage_page = tk.Frame(self.main_frame, bg="#F1F5F9")
        self.manage_page.place(relx=0, rely=0, relwidth=1, relheight=1)

        # Add Page
        self.add_page = tk.Frame(self.main_frame, bg="#F1F5F9")
        self.add_page.place(relx=0, rely=0, relwidth=1, relheight=1)

        # Search Students Page
        self.search_page = tk.Frame(self.main_frame, bg="#F1F5F9")
        self.search_page.place(relx=0, rely=0, relwidth=1, relheight=1)


        # Card Frame
        self.cards_frame = tk.Frame(self.dashboard_page, bg="#F1F5F9")
        self.cards_frame.pack(anchor="center", padx=10, pady=10)

        # Total no of Students Card
        self.total_students_number_card = tk.Frame(self.cards_frame, bg="#FFFFFF", width=250, height=140)
        self.total_students_number_card.pack(side="left", padx=10)
        self.total_students_number_card.pack_propagate(False)

        # Card Text
        tk.Label(self.total_students_number_card, text="TOTAL STUDENTS", bg="#FFFFFF", fg="#64748B",
                 font=("Arial", 11, "bold")).pack(pady=(20, 5))

        tk.Label(self.total_students_number_card, text=str(self.get_total_students()), bg="#FFFFFF", fg="#172554",
                 font=("Arial", 28, "bold")).pack()

        # Total no of Department Card
        self.total_departments_number_card = tk.Frame(self.cards_frame, bg="#FFFFFF", width=250, height=140)
        self.total_departments_number_card.pack(side="left", padx=10)
        self.total_departments_number_card.pack_propagate(False)

        # Quick Actions Section
        self.quick_actions_heading = tk.Label(
            self.dashboard_page,
            text="QUICK ACTIONS",
            font=("Arial", 16, "bold"),
            fg="#172554",
            bg="#F1F5F9"
        )
        self.quick_actions_heading.pack(anchor="w", padx=30, pady=(30, 15))
        # Quick Frame
        self.quick_actions_frame = tk.Frame(self.dashboard_page, bg="#F1F5F9")
        self.quick_actions_frame.pack(anchor="w", padx=30)

        # Quick Action: Add Student
        self.quick_add_student_button = tk.Button(self.quick_actions_frame, text="Add Student", bg="#172554", fg="#FFFFFF", font=("Arial", 12, "bold"), relief="flat",activebackground="#CFE3F1", activeforeground="#172554",cursor="hand2", width=20, height=2,command=lambda: self.show_page(self.add_page))
        self.quick_add_student_button.pack(side="left", padx=5)

        # Quick Action: Manage Student
        self.quick_manage_student_button = tk.Button(self.quick_actions_frame, text="Manage Students", bg="#172554",fg="#FFFFFF", font=("Arial", 12, "bold"), relief="flat",activebackground="#CFE3F1", activeforeground="#172554",cursor="hand2", width=20, height=2,command=lambda: self.show_page(self.manage_page))
        self.quick_manage_student_button.pack(side="left", padx=5)

        # Quick Action: Search Student
        self.quick_search_student_button = tk.Button(self.quick_actions_frame, text="Search Students", bg="#172554",fg="#FFFFFF", font=("Arial", 12, "bold"), relief="flat",activebackground="#CFE3F1", activeforeground="#172554",cursor="hand2", width=20, height=2,command=lambda: self.show_page(self.search_page))
        self.quick_search_student_button.pack(side="left", padx=5)
        # Card Text
        tk.Label(self.total_departments_number_card, text="TOTAL DEPARTMENTS ", bg="#FFFFFF", fg="#64748B",font=("Arial", 11, "bold")).pack(pady=(20, 5))

        tk.Label(self.total_departments_number_card, text=str(self.get_total_departments()), bg="#FFFFFF", fg="#172554", font=("Arial", 28, "bold")).pack()
        # Dashboard button
        self.dashboard_button = tk.Button(self.side_bar_frame, text="Dashboard", bg="#172554", fg="#FFFFFF",font=("Arial", 12), relief="flat", activebackground="#CFE3F1",activeforeground="#172554", cursor="hand2", height=2, width=25, anchor="w",padx=15, pady=8, command=lambda: self.show_page(self.dashboard_page))

        self.dashboard_button.pack(fill="x")

        # Manage Button
        self.manage_student_button = tk.Button(self.side_bar_frame, text="Manage Students", bg="#172554", fg="#FFFFFF",font=("Arial", 12), relief="flat", activebackground="#CFE3F1",activeforeground="#172554", cursor="hand2", height=2, width=25,anchor="w", padx=15, pady=8,command=lambda: self.show_page(self.manage_page))

        self.manage_student_button.pack(fill="x", pady=5)

        # Add student button
        self.add_student_button = tk.Button(self.side_bar_frame, text="Add Student", bg="#172554",fg="#FFFFFF",font=("Arial", 12), relief="flat", activebackground="#CFE3F1",activeforeground="#172554", cursor="hand2", height=2, width=25, anchor="w",padx=15, pady=8,command=lambda: self.show_page(self.add_page))

        self.add_student_button.pack(fill="x", pady=5)

        # Search student button
        self.search_student_button = tk.Button(self.side_bar_frame, text="Search Student", bg="#172554", fg="#FFFFFF",font=("Arial", 12), relief="flat", activebackground="#CFE3F1",activeforeground="#172554", cursor="hand2", height=2, width=25,anchor="w", padx=15, pady=8,command=lambda: self.show_page(self.search_page))

        self.search_student_button.pack(fill="x", pady=5)

        # Display Dashboard initially
        self.show_page(self.dashboard_page)

    def show_page(self, x): # Opening new pages
        x.tkraise()

    def get_total_students(self):
        student_list = self.system.view_students()
        return(len(student_list))

    def get_total_departments(self):
        students = self.system.view_students()
        departments = set(student.department for student in students)
        return len(departments)

    def run(self):
        self.root.mainloop()




