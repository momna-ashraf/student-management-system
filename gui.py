import tkinter as tk

class StudentManagementGUI():
    def __init__(self,system):
        self.system = system
        self.root = tk.Tk()
        self.root.geometry("1100x700")
        self.root.minsize(900,600)
        self.root.title("Student Management System")

        self.side_bar_frame = tk.Frame(self.root,bg = "#172554",width= 275,height=700)
        self.side_bar_frame.pack(fill="y",expand=False,anchor="w",side="left")
        self.side_bar_frame.pack_propagate(False)

        self.side_bar_title = tk.Label(self.side_bar_frame,text="Student Management",bg="#172554",fg="#FFFFFF",font=("Arial",16,"bold"),justify="left",anchor="w",wraplength=180)
        self.side_bar_title.pack(padx=20, pady=25,fill= "x")

        self.dashboard_button = tk.Button(self.side_bar_frame,text="Dashboard",bg="#172554",fg = "#FFFFFF",font = ("Arial",12),relief="flat",activebackground="#CFE3F1",activeforeground="#172554",cursor="hand2",height=2,width=25,anchor="w",padx = 15,pady = 8)

        self.dashboard_button.pack(fill="x")

        self.manage_student_button = tk.Button(self.side_bar_frame, text="Manage Students", bg="#172554", fg="#FFFFFF",font=("Arial", 12), relief="flat", activebackground="#CFE3F1",activeforeground="#172554", cursor="hand2", height=2, width=25, anchor="w", padx=15, pady=8)

        self.manage_student_button.pack(fill = "x",pady = 5)

        self.add_student_button = tk.Button(self.side_bar_frame, text="Add Student", bg="#172554", fg="#FFFFFF",font=("Arial", 12), relief="flat",activebackground="#CFE3F1",activeforeground="#172554",cursor="hand2", height=2, width=25, anchor="w", padx=15, pady=8)

        self.add_student_button.pack(fill="x",pady = 5)

        self.search_student_button = tk.Button(self.side_bar_frame, text="Search Student", bg="#172554", fg="#FFFFFF",font=("Arial", 12), relief="flat", activebackground="#CFE3F1",activeforeground="#172554",cursor="hand2", height=2, width=25, anchor="w", padx=15, pady=8)

        self.search_student_button.pack(fill="x",pady= 5)

        self.main_frame = tk.Frame(self.root,bg = "#F1F5F9",width= 825,height=700)
        self.main_frame.pack(fill = "both",expand=True,anchor="e",side="left")





    def run(self):
        self.root.mainloop()




