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

        self.main_frame = tk.Frame(self.root,bg = "#F1F5F9",width= 825,height=700)
        self.main_frame.pack(fill = "both",expand=True,anchor="e",side="left")




    def run(self):
        self.root.mainloop()




