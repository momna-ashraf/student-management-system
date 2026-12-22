
import tkinter as tk
from tkinter import ttk, messagebox
from student import Student


class StudentManagementGUI:
    # COLOUR THEME
    PRIMARY_COLOR = "#172554"  # Navy
    SECONDARY_COLOR = "#1E3A8A"  # Lighter navy
    BACKGROUND_COLOR = "#F1F5F9"  # Soft grey
    CARD_COLOR = "#FFFFFF"  # White
    TEXT_COLOR = "#172554"  # Main text
    SECONDARY_TEXT_COLOR = "#64748B"  # Muted text
    ACCENT_COLOR = "#CFE3F1"  # Light blue
    BORDER_COLOR = "#CBD5E1"  # Light border

    # TYPOGRAPHY
    HEADING_FONT = ("Arial", 24, "bold")
    SUBHEADING_FONT = ("Arial", 16, "bold")
    BODY_FONT = ("Arial", 11)
    BUTTON_FONT = ("Arial", 11, "bold")
    LABEL_FONT = ("Arial", 11, "bold")

    # SPACING
    SMALL_SPACING = 5
    MEDIUM_SPACING = 10
    LARGE_SPACING = 30

    def __init__(self, system):
        self.system = system
        self.root = tk.Tk()
        self.root.geometry("1100x700")
        self.root.minsize(900, 600)
        self.root.title("Student Management System")

        # Side Bar Frame
        self.side_bar_frame = tk.Frame(
            self.root,
            bg=self.PRIMARY_COLOR,
            width=275,
            height=700
        )
        self.side_bar_frame.pack(
            fill="y",
            expand=False,
            anchor="w",
            side="left"
        )
        self.side_bar_frame.pack_propagate(False)

        self.side_bar_title = tk.Label(
            self.side_bar_frame,
            text="Student Management",
            bg=self.PRIMARY_COLOR,
            fg=self.CARD_COLOR,
            font=self.SUBHEADING_FONT,
            justify="left",
            anchor="w",
            wraplength=180
        )
        self.side_bar_title.pack(padx=20, pady=25, fill="x")

        # Main Frame
        self.main_frame = tk.Frame(
            self.root,
            bg=self.BACKGROUND_COLOR,
            width=825,
            height=700
        )
        self.main_frame.pack(
            fill="both",
            expand=True,
            anchor="e",
            side="left"
        )

        # Dashboard page
        self.dashboard_page = tk.Frame(
            self.main_frame,
            bg=self.BACKGROUND_COLOR
        )
        self.dashboard_page.place(
            relx=0,
            rely=0,
            relwidth=1,
            relheight=1
        )


        # Manage Page
        self.manage_page = tk.Frame(
            self.main_frame,
            bg=self.BACKGROUND_COLOR
        )
        self.manage_page.place(
            relx=0,
            rely=0,
            relwidth=1,
            relheight=1
        )

        # Add Page
        self.add_page = tk.Frame(
            self.main_frame,
            bg=self.BACKGROUND_COLOR
        )
        self.add_page.place(
            relx=0,
            rely=0,
            relwidth=1,
            relheight=1
        )


        # DASHBOARD LAYOUT

        # Dashboard Heading
        tk.Label(
            self.dashboard_page,
            text="Welcome to Student Management System",
            font=self.HEADING_FONT,
            bg=self.BACKGROUND_COLOR,
            fg=self.TEXT_COLOR
        ).pack(pady=(25, 5))

        tk.Label(
            self.dashboard_page,
            text="Manage your student records efficiently",
            font=self.BODY_FONT,
            bg=self.BACKGROUND_COLOR,
            fg=self.SECONDARY_TEXT_COLOR
        ).pack(pady=(0, 15))

        # FOUR STATISTICS CARDS
        self.cards_frame = tk.Frame(
            self.dashboard_page,
            bg=self.BACKGROUND_COLOR
        )
        self.cards_frame.pack(fill="x", padx=15, pady=10)

        self.dashboard_stat_labels = {}

        card_details = [
            ("TOTAL STUDENTS", "total_students"),
            ("DEPARTMENTS", "total_departments"),
            ("AVERAGE MARKS", "average_marks"),
            ("PASS RATE", "pass_rate")
        ]

        for title, key in card_details:

            card = tk.Frame(
                self.cards_frame,
                bg=self.CARD_COLOR,
                height=120
            )
            card.pack(
                side="left",
                fill="both",
                expand=True,
                padx=6
            )
            card.pack_propagate(False)

            tk.Label(
                card,
                text=title,
                bg=self.CARD_COLOR,
                fg=self.SECONDARY_TEXT_COLOR,
                font=self.LABEL_FONT
            ).pack(pady=(20, 8))

            value_label = tk.Label(
                card,
                text="0",
                bg=self.CARD_COLOR,
                fg=self.TEXT_COLOR,
                font=("Arial", 24, "bold")
            )
            value_label.pack()

            self.dashboard_stat_labels[key] = value_label

        # ACADEMIC PERFORMANCE SECTION
        self.performance_heading = tk.Label(
            self.dashboard_page,
            text="ACADEMIC PERFORMANCE",
            font=self.SUBHEADING_FONT,
            fg=self.TEXT_COLOR,
            bg=self.BACKGROUND_COLOR
        )
        self.performance_heading.pack(
            anchor="w",
            padx=30,
            pady=(25, 10)
        )

        self.performance_frame = tk.Frame(
            self.dashboard_page,
            bg=self.CARD_COLOR
        )
        self.performance_frame.pack(
            fill="x",
            padx=30,
            pady=5
        )

        self.performance_stat_labels = {}

        performance_details = [
            ("Passed Students", "passed_students"),
            ("Failed Students", "failed_students"),
            ("Highest Marks", "highest_marks"),
            ("Lowest Marks", "lowest_marks")
        ]

        for title, key in performance_details:

            item_frame = tk.Frame(
                self.performance_frame,
                bg=self.CARD_COLOR
            )
            item_frame.pack(
                side="left",
                fill="both",
                expand=True,
                padx=5,
                pady=15
            )

            tk.Label(
                item_frame,
                text=title,
                bg=self.CARD_COLOR,
                fg=self.SECONDARY_TEXT_COLOR,
                font=self.BODY_FONT
            ).pack()

            value_label = tk.Label(
                item_frame,
                text="0",
                bg=self.CARD_COLOR,
                fg=self.TEXT_COLOR,
                font=self.SUBHEADING_FONT
            )
            value_label.pack(pady=5)

            self.performance_stat_labels[key] = value_label

        # QUICK ACTIONS
        self.quick_actions_heading = tk.Label(
            self.dashboard_page,
            text="QUICK ACTIONS",
            font=self.SUBHEADING_FONT,
            fg=self.TEXT_COLOR,
            bg=self.BACKGROUND_COLOR
        )
        self.quick_actions_heading.pack(
            anchor="w",
            padx=30,
            pady=(25, 10)
        )

        self.quick_actions_frame = tk.Frame(
            self.dashboard_page,
            bg=self.BACKGROUND_COLOR
        )
        self.quick_actions_frame.pack(fill="x", padx=30)

        # Manage Students Button
        self.quick_manage_student_button = tk.Button(
            self.quick_actions_frame,
            text="Manage Students",
            bg=self.PRIMARY_COLOR,
            fg=self.CARD_COLOR,
            font=self.BUTTON_FONT,
            relief="flat",
            activebackground=self.ACCENT_COLOR,
            activeforeground=self.TEXT_COLOR,
            cursor="hand2",
            width=20,
            height=2,
            command=lambda: self.show_page(self.manage_page)
        )
        self.quick_manage_student_button.pack(side="left", padx=5)

        self.add_hover_effect(
            self.quick_manage_student_button,
            self.PRIMARY_COLOR,
            self.ACCENT_COLOR,
            self.CARD_COLOR,
            self.TEXT_COLOR
        )

        # Add Student Button
        self.quick_add_student_button = tk.Button(
            self.quick_actions_frame,
            text="Add Student",
            bg=self.PRIMARY_COLOR,
            fg=self.CARD_COLOR,
            font=self.BUTTON_FONT,
            relief="flat",
            activebackground=self.ACCENT_COLOR,
            activeforeground=self.TEXT_COLOR,
            cursor="hand2",
            width=20,
            height=2,
            command=lambda: self.show_page(self.add_page)
        )
        self.quick_add_student_button.pack(side="right", padx=5)

        self.add_hover_effect(
            self.quick_add_student_button,
            self.PRIMARY_COLOR,
            self.ACCENT_COLOR,
            self.CARD_COLOR,
            self.TEXT_COLOR
        )


        # --------------------------------------------------
        # MANAGE PAGE LAYOUT

        # Heading
        self.manage_heading = tk.Label(
            self.manage_page,
            text="Manage Students",
            font=("Arial", 24, "bold"),
            fg=self.TEXT_COLOR,
            bg=self.BACKGROUND_COLOR
        )
        self.manage_heading.pack(anchor="w", padx=30, pady=30)

        # Search Student Frame
        self.search_frame = tk.Frame(
            self.manage_page,
            bg=self.BACKGROUND_COLOR
        )
        self.search_frame.pack(fill="x", padx=30, pady=5)

        # First Row: Search Entry and Dropdown
        self.search_input_frame = tk.Frame(
            self.search_frame,
            bg=self.BACKGROUND_COLOR
        )
        self.search_input_frame.pack(fill="x", pady=5)

        # Search Entry
        self.search_entry = tk.Entry(
            self.search_input_frame,
        )
        self.style_entry(self.search_entry)
        self.search_entry.pack(
            side="left",
            fill="x",
            expand=True,
            ipady=7,
            padx=(0, 10)
        )

        # Search Type Dropdown
        self.search_type = ttk.Combobox(
            self.search_input_frame,
            values=["ID", "Name", "Department"],
            state="readonly",
            font=("Arial", 11),
            width=18
        )
        self.search_type.pack(side="right", ipady=5)
        self.search_type.set("ID")

        # Table Frame
        self.table_frame = tk.Frame(
            self.manage_page,
            bg=self.CARD_COLOR
        )
        self.table_frame.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=10
        )

        # Student Table
        self.student_table = ttk.Treeview(
            self.table_frame,
            columns=("ID", "Name", "Age", "Department", "Marks"),
            show="headings"
        )

        self.student_scrollbar = ttk.Scrollbar(
            self.table_frame,
            orient="vertical",
            command=self.student_table.yview
        )

        self.student_table.configure(
            yscrollcommand=self.student_scrollbar.set
        )

        self.student_table.pack(
            side="left",
            fill="both",
            expand=True
        )
        self.student_scrollbar.pack(side="right", fill="y")

        self.student_table.heading("ID", text="Student ID")
        self.student_table.heading("Name", text="Name")
        self.student_table.heading("Age", text="Age")
        self.student_table.heading("Department", text="Department")
        self.student_table.heading("Marks", text="Marks")

        self.student_table.column("ID", width=100, anchor="center")
        self.student_table.column("Name", width=180)
        self.student_table.column("Age", width=70, anchor="center")
        self.student_table.column("Department", width=200)
        self.student_table.column("Marks", width=100, anchor="center")

        self.style_treeview()

        # Action Frame
        self.action_frame = tk.Frame(
            self.manage_page,
            bg=self.BACKGROUND_COLOR
        )
        self.action_frame.pack(fill="x", padx=30, pady=10)

        # Update Button
        self.update_button = tk.Button(
            self.action_frame,
            text="Update Student",
            bg=self.PRIMARY_COLOR,
            fg=self.CARD_COLOR,
            font=("Arial", 11, "bold"),
            relief="flat",
            cursor="hand2",
            width=18,
            height=2,
            command=self.update_student
        )
        self.update_button.pack(side="left", padx=5)
        self.add_hover_effect(
            self.update_button,
            self.PRIMARY_COLOR,
            self.ACCENT_COLOR,
            self.CARD_COLOR,
            self.TEXT_COLOR
        )

        # Delete Button
        self.delete_button = tk.Button(
            self.action_frame,
            text="Delete Student",
            bg=self.PRIMARY_COLOR,
            fg=self.CARD_COLOR,
            font=("Arial", 11, "bold"),
            relief="flat",
            cursor="hand2",
            width=18,
            height=2,
            command=self.delete_student
        )
        self.delete_button.pack(side="left", padx=5)
        self.add_hover_effect(
            self.delete_button,
            self.PRIMARY_COLOR,
            self.ACCENT_COLOR,
            self.CARD_COLOR,
            self.TEXT_COLOR
        )

        # Clear Search Button
        self.clear_search_button = tk.Button(
            self.action_frame,
            text="Clear Search",
            bg=self.BORDER_COLOR,
            fg=self.TEXT_COLOR,
            font=("Arial", 11, "bold"),
            relief="flat",
            cursor="hand2",
            width=15,
            height=2,
            command=self.clear_search
        )
        self.clear_search_button.pack(side="right", padx=5)
        self.add_hover_effect(
            self.clear_search_button,
            self.PRIMARY_COLOR,
            self.ACCENT_COLOR,
            self.CARD_COLOR,
            self.TEXT_COLOR
        )

        # Search Button
        self.search_button = tk.Button(
            self.action_frame,
            text="Search",
            bg=self.PRIMARY_COLOR,
            fg=self.CARD_COLOR,
            font=("Arial", 11, "bold"),
            relief="flat",
            cursor="hand2",
            width=15,
            height=2,
            command=self.search_student
        )
        self.search_button.pack(side="right", padx=5)
        self.add_hover_effect(
            self.search_button,
            self.PRIMARY_COLOR,
            self.ACCENT_COLOR,
            self.CARD_COLOR,
            self.TEXT_COLOR
        )

        # --------------------------------------------------
        # ADD PAGE LAYOUT

        # Heading
        self.add_heading = tk.Label(
            self.add_page,
            text="Add Students",
            font=("Arial", 24, "bold"),
            fg=self.TEXT_COLOR,
            bg=self.BACKGROUND_COLOR
        )
        self.add_heading.pack(anchor="w", padx=30, pady=30)

        # Form Frame
        form_frame = tk.Frame(
            self.add_page,
            bg=self.BACKGROUND_COLOR
        )
        form_frame.pack(padx=30, pady=10, fill="x")

        # Store Entry widgets
        self.add_entries = {}

        fields = ["Student ID", "Name", "Age", "Department", "Marks"]

        for index, field in enumerate(fields):
            tk.Label(
                form_frame,
                text=field,
                font=("Arial", 11, "bold"),
                bg=self.BACKGROUND_COLOR,
                fg=self.TEXT_COLOR
            ).pack(anchor="w", pady=(8, 3))

            entry = tk.Entry(
                form_frame,
            )
            self.style_entry(entry)
            entry.pack(fill="x", ipady=5)
            self.add_entries[field] = entry

        # Action Frame
        self.action_frame_add = tk.Frame(
            self.add_page,
            bg=self.BACKGROUND_COLOR
        )
        self.action_frame_add.pack(fill="x", padx=30, pady=10)

        # Add Button
        self.add_button = tk.Button(
            self.action_frame_add,
            text="Add Student",
            bg=self.PRIMARY_COLOR,
            fg=self.CARD_COLOR,
            font=("Arial", 11, "bold"),
            relief="flat",
            cursor="hand2",
            width=18,
            height=2,
            command=self.add_student
        )
        self.add_button.pack(side="left", padx=5)
        self.add_hover_effect(
            self.add_button,
            self.PRIMARY_COLOR,
            self.ACCENT_COLOR,
            self.CARD_COLOR,
            self.TEXT_COLOR
        )

        # Clear Button
        self.clear_button = tk.Button(
            self.action_frame_add,
            text="Clear",
            bg=self.PRIMARY_COLOR,
            fg=self.CARD_COLOR,
            font=("Arial", 11, "bold"),
            relief="flat",
            cursor="hand2",
            width=18,
            height=2,
            command=self.clear_entry
        )
        self.clear_button.pack(side="right", padx=5)
        self.add_hover_effect(
            self.clear_button,
            self.PRIMARY_COLOR,
            self.ACCENT_COLOR,
            self.CARD_COLOR,
            self.TEXT_COLOR
        )

        # --------------------------------------------------
        # SIDEBAR NAVIGATION BUTTONS

        # Dashboard button
        self.dashboard_button = tk.Button(
            self.side_bar_frame,
            text="Dashboard",
            bg=self.PRIMARY_COLOR,
            fg=self.CARD_COLOR,
            font=("Arial", 12),
            relief="flat",
            activebackground=self.ACCENT_COLOR,
            activeforeground=self.TEXT_COLOR,
            cursor="hand2",
            height=2,
            width=25,
            anchor="w",
            padx=15,
            pady=8,
            command=lambda: self.show_page(self.dashboard_page)
        )
        self.dashboard_button.pack(fill="x")
        self.add_hover_effect(
            self.dashboard_button,
            self.PRIMARY_COLOR,
            self.ACCENT_COLOR,
            self.CARD_COLOR,
            self.TEXT_COLOR
        )

        # Manage Button
        self.manage_student_button = tk.Button(
            self.side_bar_frame,
            text="Manage Students",
            bg=self.PRIMARY_COLOR,
            fg=self.CARD_COLOR,
            font=("Arial", 12),
            relief="flat",
            activebackground=self.ACCENT_COLOR,
            activeforeground=self.TEXT_COLOR,
            cursor="hand2",
            height=2,
            width=25,
            anchor="w",
            padx=15,
            pady=8,
            command=lambda: self.show_page(self.manage_page)
        )
        self.manage_student_button.pack(fill="x", pady=5)
        self.add_hover_effect(
            self.manage_student_button,
            self.PRIMARY_COLOR,
            self.ACCENT_COLOR,
            self.CARD_COLOR,
            self.TEXT_COLOR
        )

        # Add student button
        self.add_student_button = tk.Button(
            self.side_bar_frame,
            text="Add Student",
            bg=self.PRIMARY_COLOR,
            fg=self.CARD_COLOR,
            font=("Arial", 12),
            relief="flat",
            activebackground=self.ACCENT_COLOR,
            activeforeground=self.TEXT_COLOR,
            cursor="hand2",
            height=2,
            width=25,
            anchor="w",
            padx=15,
            pady=8,
            command=lambda: self.show_page(self.add_page)
        )
        self.add_student_button.pack(fill="x", pady=5)
        self.add_hover_effect(
            self.add_student_button,
            self.PRIMARY_COLOR,
            self.ACCENT_COLOR,
            self.CARD_COLOR,
            self.TEXT_COLOR
        )

        # Display Dashboard initially
        self.show_page(self.dashboard_page)
        self.load_students()

    def update_student(self):
        data = self.get_selected_student()
        if data is None:
            return False

        self.update_window = tk.Toplevel(self.root)
        self.update_window.title("Update Student")
        self.update_window.geometry("450x500")
        self.update_window.resizable(False, False)
        self.update_window.configure(bg=self.BACKGROUND_COLOR)

        tk.Label(
            self.update_window,
            text="Update Student Details",
            font=("Arial", 20, "bold"),
            bg=self.BACKGROUND_COLOR,
            fg=self.TEXT_COLOR
        ).pack(pady=20)

        # Form Frame
        form_frame = tk.Frame(
            self.update_window,
            bg=self.BACKGROUND_COLOR
        )
        form_frame.pack(padx=30, pady=10, fill="x")

        # Store Entry widgets
        self.update_entries = {}

        fields = ["Student ID", "Name", "Age", "Department", "Marks"]

        for index, field in enumerate(fields):
            tk.Label(
                form_frame,
                text=field,
                font=("Arial", 11, "bold"),
                bg=self.BACKGROUND_COLOR,
                fg=self.TEXT_COLOR
            ).pack(anchor="w", pady=(8, 3))

            entry = tk.Entry(
                form_frame,
            )
            self.style_entry(entry)
            entry.pack(fill="x", ipady=5)

            entry.insert(0, data[index])

            self.update_entries[field] = entry

        # Make Student ID read-only
        self.update_entries["Student ID"].config(state="readonly")

        # Button Frame
        button_frame = tk.Frame(
            self.update_window,
            bg=self.BACKGROUND_COLOR
        )
        button_frame.pack(pady=20)

        # Save Button
        tk.Button(
            button_frame,
            text="Save Changes",
            bg=self.PRIMARY_COLOR,
            fg=self.CARD_COLOR,
            font=("Arial", 11, "bold"),
            command=lambda: self.save_updated_student(data)
        ).pack(side="left", padx=10)

        # Cancel Button
        tk.Button(
            button_frame,
            text="Cancel",
            bg=self.BORDER_COLOR,
            fg=self.TEXT_COLOR,
            font=("Arial", 11, "bold"),
            command=self.update_window.destroy
        ).pack(side="left", padx=10)

    def save_updated_student(self, data):
        student_id = data[0]
        valid_entries = []
        fields = ["Name", "Age", "Department", "Marks"]

        for index, field in enumerate(fields, start=1):
            new_value = self.update_entries[field].get()

            if str(data[index]) != new_value:
                if field == "Name":
                    is_valid = self.check_valid_text(new_value, field)
                    if not is_valid[0]:
                        self.show_message("Error", is_valid[1])
                        return
                    valid_entries.append(("Name", is_valid[1]))

                if field == "Age":
                    is_valid = self.check_valid_age(new_value)
                    if not is_valid[0]:
                        self.show_message("Error", is_valid[1])
                        return
                    valid_entries.append(("Age", is_valid[1]))

                if field == "Department":
                    is_valid = self.check_valid_text(new_value, field)
                    if not is_valid[0]:
                        self.show_message("Error", is_valid[1])
                        return
                    valid_entries.append(("Department", is_valid[1]))

                if field == "Marks":
                    is_valid = self.check_valid_marks(new_value)
                    if not is_valid[0]:
                        self.show_message("Error", is_valid[1])
                        return
                    valid_entries.append(("Marks", is_valid[1]))

        if valid_entries == []:
            self.update_window.destroy()
            return

        for field, value in valid_entries:
            success = self.system.update_student(
                student_id,
                field.lower(),
                value
            )

            if not success:
                self.show_message(
                    "Error",
                    f"Failed to update {field}. Please try again."
                )
                return

        self.load_students()
        self.update_dashboard_statistics()
        self.update_window.destroy()
        self.show_message(
            "Information",
            "Student details updated successfully!"
        )

    def add_student(self):
        student_id = self.add_entries["Student ID"].get()
        name = self.add_entries["Name"].get()
        age = self.add_entries["Age"].get()
        department = self.add_entries["Department"].get()
        marks = self.add_entries["Marks"].get()

        try:
            student_id = int(student_id)
            if student_id <= 0:
                self.show_message("Error", "Student ID must be positive.")
                return
        except ValueError:
            self.show_message(
                "Error",
                "Student ID must be a valid integer."
            )
            return

        valid_name = self.check_valid_text(name, "Name")
        if not valid_name[0]:
            self.show_message("Error", valid_name[1])
            return

        valid_age = self.check_valid_age(age)
        if not valid_age[0]:
            self.show_message("Error", valid_age[1])
            return

        valid_department = self.check_valid_text(department, "Department")
        if not valid_department[0]:
            self.show_message("Error", valid_department[1])
            return

        valid_marks = self.check_valid_marks(marks)
        if not valid_marks[0]:
            self.show_message("Error", valid_marks[1])
            return

        student = Student(
            student_id,
            valid_name[1],
            valid_age[1],
            valid_department[1],
            valid_marks[1]
        )

        added = self.system.add_student(student)

        if not added:
            self.show_message(
                "Error",
                "Student couldn't be added. Check whether the ID already exists."
            )
            return

        self.load_students()
        self.update_dashboard_statistics()
        self.clear_entry()

        self.show_message(
            "Information",
            "Student added successfully!"
        )

    def delete_student(self):
        data = self.get_selected_student()
        if data is None:
            return False

        answer = messagebox.askyesno(
            "Confirmation",
            f"Do you want to delete ID: {data[0]} student?"
        )

        if not answer:
            return False

        id_delete = data[0]

        deleted = self.system.delete_student(id_delete)
        if not deleted:
            self.show_message(
                "Error",
                "Failed to delete Selected Student Data. Please try again."
            )
            return

        self.load_students()
        self.update_dashboard_statistics()
        self.show_message(
            "Information",
            "Student details deleted successfully!"
        )

    def search_student(self):
        search_value = self.search_entry.get().strip()
        search_type = self.search_type.get().lower()

        if search_value == "":
            self.show_message("Warning", "Please enter a search value.")
            return

        if search_type == "id":
            try:
                search_value = int(search_value)

                if search_value <= 0:
                    self.show_message("Error", "Student ID must be positive.")
                    return

            except ValueError:
                self.show_message(
                    "Error",
                    "Student ID must be a valid integer."
                )
                return

        students = self.system.search_student(search_value, search_type)

        for row in self.student_table.get_children():
            self.student_table.delete(row)

        if not students:
            self.show_message(
                "Information",
                "No matching students found."
            )
            return

        # Display matching students
        for student in students:
            self.student_table.insert(
                "",
                "end",
                values=(
                    student.id,
                    student.name,
                    student.age,
                    student.department,
                    student.marks
                )
            )

    def clear_search(self):
        self.search_entry.delete(0, tk.END)
        self.search_type.set("ID")
        self.load_students()

    def clear_entry(self):
        for i in self.add_entries:
            self.add_entries[i].delete(0, tk.END)
        self.load_students()

    def show_page(self, page):

        page.tkraise()

        navigation_buttons = {
            self.dashboard_page: self.dashboard_button,
            self.manage_page: self.manage_student_button,
            self.add_page: self.add_student_button
        }

        for button in navigation_buttons.values():
            button.config(
                bg=self.PRIMARY_COLOR,
                fg=self.CARD_COLOR
            )

        active_button = navigation_buttons[page]

        active_button.config(
            bg=self.ACCENT_COLOR,
            fg=self.TEXT_COLOR
        )

        self.update_dashboard_statistics()



    def load_students(self):
        students = self.system.view_students()

        for row in self.student_table.get_children():
            self.student_table.delete(row)

        for student in students:
            self.student_table.insert(
                "",
                "end",
                values=(
                    student.id,
                    student.name,
                    student.age,
                    student.department,
                    student.marks
                )
            )

    def get_selected_student(self):
        selected = self.student_table.selection()

        if selected:
            return self.student_table.item(selected[0])["values"]
        else:
            self.show_message("Warning", "Kindly select a student")
            return None

    def check_valid_age(self, age):
        try:
            age = int(age)
            if age < 15 or age > 30:
                return False, "Age must be between 15 and 30"
            return True, age
        except ValueError:
            return False, "Age must be a number"

    def check_valid_text(self, value, field_name):
        if value.strip() == "":
            return False, f"{field_name} can't be empty"

        if value.replace(" ", "").isalpha():
            return True, value.title()

        return False, f"{field_name} should contain only letters and spaces."

    def check_valid_marks(self, marks):
        try:
            marks = int(marks)
            if 0 <= marks <= 100:
                return True, marks
            return False, "Marks must be between 0 to 100"
        except ValueError:
            return False, "Please enter a valid integer for the marks."



    def show_message(self, message_type, message):
        if message_type == "Warning":
            messagebox.showwarning("Warning", message)
        elif message_type == "Error":
            messagebox.showerror("Error", message)
        else:
            messagebox.showinfo("Information", message)

    def add_hover_effect(self, button, normal_bg, hover_bg,
                         normal_fg, hover_fg):
        button.bind(
            "<Enter>",
            lambda event: button.config(
                bg=hover_bg,
                fg=hover_fg
            )
        )

        button.bind(
            "<Leave>",
            lambda event: button.config(
                bg=normal_bg,
                fg=normal_fg
            )
        )

    def style_entry(self, entry):
        entry.config(
            font=self.BODY_FONT,
            bg=self.CARD_COLOR,
            fg=self.TEXT_COLOR,
            relief="flat",
            insertbackground=self.TEXT_COLOR,
            highlightthickness=1,
            highlightbackground=self.BORDER_COLOR,
            highlightcolor=self.SECONDARY_COLOR
        )


    def update_dashboard_statistics(self):

        statistics = self.system.get_dashboard_statistics()

        # Update the four main cards
        self.dashboard_stat_labels["total_students"].config(
            text=str(statistics["total_students"])
        )

        self.dashboard_stat_labels["total_departments"].config(
            text=str(statistics["total_departments"])
        )

        self.dashboard_stat_labels["average_marks"].config(
            text=str(statistics["average_marks"])
        )

        self.dashboard_stat_labels["pass_rate"].config(
            text=f'{statistics["pass_rate"]}%'
        )

        # Update academic performance
        self.performance_stat_labels["passed_students"].config(
            text=str(statistics["passed_students"])
        )

        self.performance_stat_labels["failed_students"].config(
            text=str(statistics["failed_students"])
        )

        highest = statistics["highest_marks"]
        lowest = statistics["lowest_marks"]

        self.performance_stat_labels["highest_marks"].config(
            text=str(highest) if highest is not None else "N/A"
        )

        self.performance_stat_labels["lowest_marks"].config(
            text=str(lowest) if lowest is not None else "N/A"
        )


    def style_treeview(self):
        style = ttk.Style()

        style.theme_use("clam")
        style.configure(
            "Treeview",
            background=self.CARD_COLOR,
            foreground=self.TEXT_COLOR,
            rowheight=35,
            fieldbackground=self.CARD_COLOR,
            font=self.BODY_FONT
        )
        style.configure(
            "Treeview.Heading",
            background=self.PRIMARY_COLOR,
            foreground=self.CARD_COLOR,
            font=self.LABEL_FONT,
            relief="flat"
        )
        style.map(
            "Treeview",
            background=[("selected", self.ACCENT_COLOR)],
            foreground=[("selected", self.TEXT_COLOR)]
        )
        style.map(
            "Treeview.Heading",
            background=[("active", self.SECONDARY_COLOR)]
        )
    def run(self):
        self.root.mainloop()
