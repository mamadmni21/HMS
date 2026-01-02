import tkinter as tk
from tkinter import messagebox, ttk
from datetime import datetime, timedelta
from PIL import Image, ImageTk
import mysql.connector

department_icons = {
    "Monitoring Dashboard": "📊",
    "Human Resource Management": "👥",
    "Project Management": "🏢",
    "Product Management": "📁",
    "Finance and Accounting": "🛒",
    "Purchasing": "🛍️",
    "Production Department": "🧰",
    "Inventory": "📦",
    "General Affairs": "📋",
    "Organization Chart": "🧑‍",
    "Reporting Tools": "📋",
    "Database Settings": "🛠️",
    "User Dashboard": "👤",
    "Create Order": "📝",
    "Order History": "📜"

}

class CompanyManagementSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Corporate Management System")
        self.root.geometry("1820x1020")
        self.root.configure(bg="#f0f0f0")

        self.subscription_end_date = datetime.now() + timedelta(days=365)
        self.timer_label = None
        self.username = ""
        self.role = ""
        self.db_connected = False  # Track DB connection status

        # In __init__, define these:
        self.db_host = "localhost"
        self.db_port = "3306"
        self.db_user = "root"
        self.db_pass = "Mamad2024#@!"
        self.db_name = "cms_2025"

        self.role_id = ""

        self.container = tk.Frame(self.root, bg="#f0f0f0", padx=10, pady=10)
        self.container.pack(fill="both", expand=True)

        self.setup_top_bar()  # Call setup_top_bar after username initialization
        self.show_login_page()

    def clear_frame(self):
        for widget in self.container.winfo_children():
            widget.destroy()

    def show_login_page(self):
        self.clear_frame()

        login_frame = tk.Frame(self.container, bg="#f0f0f0")
        login_frame.place(relx=0.5, rely=0.5, anchor="center")

        tk.Label(login_frame, text="Corporate Management System (CMS) Login", font=("Arial", 20, "bold"),
                 bg="#f0f0f0").grid(row=0, columnspan=2, pady=10)

        tk.Label(login_frame, text="Username:", font=("Arial", 12), bg="#f0f0f0").grid(row=1, column=0, sticky="e",
                                                                                       padx=5, pady=5)
        self.username_entry = tk.Entry(login_frame, font=("Arial", 12))
        self.username_entry.grid(row=1, column=1, padx=5, pady=5)

        tk.Label(login_frame, text="Password:", font=("Arial", 12), bg="#f0f0f0").grid(row=2, column=0, sticky="e",
                                                                                       padx=5, pady=5)
        self.password_entry = tk.Entry(login_frame, show="*", font=("Arial", 12))
        self.password_entry.grid(row=2, column=1, padx=5, pady=5)

        login_btn = tk.Button(login_frame, text="Login", bg="#007acc", fg="white", font=("Arial", 12, "bold"),
                              command=self.login)
        login_btn.grid(row=3, columnspan=2, pady=10)

        # Add the image to the login page only
        self.setup_image_area(login_frame)

    def login(self):
        username = self.username_entry.get()
        password = self.password_entry.get()

        try:
            conn = mysql.connector.connect(
                host=self.db_host,
                port=self.db_port,
                user=self.db_user,
                password=self.db_pass,
                database=self.db_name
            )

            cursor = conn.cursor()
            query = """
                SELECT usr_nm, usr_role_nm, usr_role_id 
                FROM usr_login 
                WHERE usr_nm = %s AND usr_pass = %s
            """
            cursor.execute(query, (username, password))
            result = cursor.fetchone()

            if result:
                # Example login logic
                self.username = result[0]  # or whatever your user field is
                self.role = result[1]  # role name e.g., "Developer"
                self.role_id = str(result[2]).strip()  # ensure role_id is a clean string like "1001"

                self.db_connected = True  # Mark DB as connected on success
                self.show_main_menu()
            else:
                messagebox.showerror("Login Failed", "Invalid username or password.")

            cursor.close()
            conn.close()

        except mysql.connector.Error as err:
            messagebox.showerror("Database Error", f"An error occurred:\n{err}")

    def logout(self):
        confirm = messagebox.askyesno("Logout", "Are you sure you want to logout?")
        if confirm:
            self.username = ""
            self.role = ""
            self.role_id = ""
            self.db_connected = False
            self.show_login_page()

    def setup_top_bar(self):
        top_frame = tk.Frame(self.root, bg="#f0f0f0")
        top_frame.pack(fill=tk.X, pady=10, padx=10)

        # Right-aligned frame for timer, settings, and logout
        timer_frame = tk.Frame(top_frame, bg="#f0f0f0")
        timer_frame.pack(side=tk.RIGHT)

        self.timer_label = tk.Label(timer_frame, text="", fg="green", font=("Arial", 12, "bold"), bg="#f0f0f0")
        self.timer_label.pack(side=tk.LEFT)

        settings_icon = tk.Button(timer_frame, text="⚙️", command=self.open_timer_settings, bg="#e0e0e0")
        settings_icon.pack(side=tk.LEFT, padx=5)

        logout_btn = tk.Button(timer_frame, text="Logout", command=self.logout, bg="#ff6b6b", fg="white",
                               font=("Arial", 10, "bold"))
        logout_btn.pack(side=tk.LEFT, padx=5)

        self.update_timer()

    def update_timer(self):
        now = datetime.now()
        remaining = self.subscription_end_date - now
        if remaining.total_seconds() > 0:
            days_left = remaining.days
            self.timer_label.config(text=f"Subscription: {days_left} days left")
        else:
            self.timer_label.config(text="Subscription expired")

        self.root.after(1000 * 60 * 60 * 6, self.update_timer)  # update every 6 hours

    def open_timer_settings(self):
        def extend_subscription():
            username = username_entry.get()
            password = password_entry.get()
            years = year_var.get()

            if username == "mamad_ex" and password == "mamad_extend_pass":
                self.subscription_end_date += timedelta(days=365 * int(years))
                self.update_timer()
                messagebox.showinfo("Success", f"Subscription extended by {years} year(s).")
                settings_window.destroy()
            else:
                messagebox.showerror("Error", "Invalid username or password")

        settings_window = tk.Toplevel(self.root)
        settings_window.title("Extend Subscription")

        tk.Label(settings_window, text="Username").grid(row=0, column=0, padx=5, pady=5)
        username_entry = tk.Entry(settings_window)
        username_entry.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(settings_window, text="Password").grid(row=1, column=0, padx=5, pady=5)
        password_entry = tk.Entry(settings_window, show="*")
        password_entry.grid(row=1, column=1, padx=5, pady=5)

        tk.Label(settings_window, text="Add Years").grid(row=2, column=0, padx=5, pady=5)
        year_var = ttk.Combobox(settings_window, values=[1, 2, 3], state="readonly")
        year_var.current(0)
        year_var.grid(row=2, column=1, padx=5, pady=5)

        tk.Button(settings_window, text="Extend", command=extend_subscription).grid(row=3, column=0, columnspan=2,
                                                                                    pady=10)

    def setup_image_area(self, parent_frame):
        # Create the image canvas only for the login page
        image_frame = tk.Frame(parent_frame, width=500, height=400, bd=2, relief=tk.SUNKEN)
        image_frame.grid(row=4, columnspan=2, pady=20)

        self.image_canvas = tk.Canvas(image_frame, width=500, height=400)
        self.image_canvas.pack()

        try:
            image = Image.open("img/login_cms.jpg")  # Replace with your image path
            image = image.resize((500, 400))
            self.photo = ImageTk.PhotoImage(image)
            self.image_canvas.create_image(0, 0, anchor="nw", image=self.photo)
        except:
            self.image_canvas.create_text(250, 200, text="Image Area (500x400)", font=("Arial", 12))

    def staff_tabs(self):
        from tkinter import ttk

        # Custom notebook style for consistent look
        style = ttk.Style()
        style.theme_use('default')

        style.configure("TNotebook.Tab", padding=[20, 10], font=("Arial", 11, "bold"),
                        background="#d0d0d0", foreground="#333", borderwidth=1)
        style.map("TNotebook.Tab",
                  background=[("selected", "#4db8ff")],
                  foreground=[("selected", "#000")])

        notebook = ttk.Notebook(self.container, style="TNotebook")
        notebook.pack(expand=True, fill='both', padx=20, pady=10)

        tabs = {
            "Purchase Order Form": "📋 Create, view, and manage purchase orders and procurement requests.",
            "HR Request Form": "🕒 Submit and manage HR-related requests such as leave, attendance, and personnel issues.",
            "Manager Request Form": "🧾 Submit approvals or requests from managers related to operations or staffing.",
            "Finance and Accounting Request Form": "📚 Manage requests related to budgets, payments, reimbursements, and financial approvals.",
            "General Affair Request Form": "📈 Submit facility, maintenance, or general service-related requests.",
        }

        for tab_name, placeholder_text in tabs.items():
            tab = tk.Frame(notebook, bg="#ffffff")
            notebook.add(tab, text=tab_name)

            label = tk.Label(tab, text=placeholder_text, font=("Arial", 14), bg="#ffffff",
                             anchor="w", justify="left", wraplength=800)
            label.pack(pady=20, padx=20)

    def show_hr_tabs(self):
        from tkinter import ttk

        # Custom notebook style
        style = ttk.Style()
        style.theme_use('default')
        style.configure("TNotebook.Tab", padding=[20, 10], font=("Arial", 11, "bold"),
                        background="#d0d0d0", foreground="#333", borderwidth=1)
        style.map("TNotebook.Tab",
                  background=[("selected", "#4db8ff")],
                  foreground=[("selected", "#000")])

        notebook = ttk.Notebook(self.container, style="TNotebook")
        notebook.pack(expand=True, fill='both', padx=20, pady=10)

        # --- Employee Management Tab ---
        employee_tab = tk.Frame(notebook, bg="white")
        notebook.add(employee_tab, text="Employee Management")

        employee_notebook = ttk.Notebook(employee_tab)
        employee_notebook.pack(expand=True, fill="both", padx=10, pady=10)

        employee_sections = {
            "Employee Directory": "📋 View and manage employee profiles, roles, and contact information.",
            "Add New Employee": None,
            "Edit Employee Data": None,
            "Attendance & Leave Management": "🕒 Track attendance, shifts, time-offs, and leave balances.",
            "Recruitment & Onboarding": "🧾 Post job openings, track applicants, and onboard new hires.",
            "Training & Development": "📚 Plan and record employee upskilling, courses, and certifications.",
            "Performance Appraisal": "📈 Conduct and track employee evaluations, feedback, and goals.",
            "Payroll & Compensation": "💰 Manage salary structures, payment history, and bonuses."
        }

        for sub_tab_name, sub_desc in employee_sections.items():
            sub_tab = tk.Frame(employee_notebook, bg="white")
            employee_notebook.add(sub_tab, text=sub_tab_name)
            label = tk.Label(sub_tab, text=sub_desc, font=("Arial", 13), bg="white", anchor="w", justify="left",
                             wraplength=800)
            label.grid(row=0, column=0, columnspan=2, sticky="w", padx=10, pady=10)
            row = 1  # start your form rows after the description label

            if sub_tab_name == "Employee Directory":
                import mysql.connector
                from tkinter import messagebox
                from tkcalendar import DateEntry

                columns = ("emp_id", "emp_full_nm", "emp_position_nm", "emp_dept_nm", "date_join", "emp_national_id")
                headings = {
                    "emp_id": "Employee ID",
                    "emp_full_nm": "Full Name",
                    "emp_position_nm": "Position",
                    "emp_dept_nm": "Department",
                    "date_join": "Join Date",
                    "emp_national_id": "National ID"
                }

                tree_eb = ttk.Treeview(sub_tab, columns=columns, show="headings")
                for col in columns:
                    tree_eb.heading(col, text=headings[col])
                    tree_eb.column(col, anchor="center", width=130)
                tree_eb.grid(row=1, column=0, columnspan=2, padx=10, pady=10, sticky="nsew")

                def load_employee_data():
                    tree_eb.delete(*tree_eb.get_children())
                    try:
                        conn = mysql.connector.connect(
                            host=self.db_host,
                            port=self.db_port,
                            user=self.db_user,
                            password=self.db_pass,
                            database=self.db_name
                        )
                        cursor = conn.cursor()
                        cursor.execute("""
                            SELECT emp_id, emp_full_nm, emp_position_nm, emp_dept_nm, date_join, emp_national_id 
                            FROM employee_dtl
                        """)
                        for row in cursor.fetchall():
                            tree_eb.insert("", "end", values=row)
                        cursor.close()
                        conn.close()
                    except mysql.connector.Error as err:
                        messagebox.showerror("Database Error", f"Error: {err}")

                def delete_selected_employee():
                    selected = tree_eb.selection()
                    if not selected:
                        messagebox.showwarning("No selection", "Please select a record to delete.")
                        return
                    confirm = messagebox.askyesno("Confirm Delete",
                                                  "Are you sure you want to delete the selected employee?")
                    if not confirm:
                        return
                    emp_id = tree_eb.item(selected[0])['values'][0]
                    try:
                        conn = mysql.connector.connect(
                            host=self.db_host,
                            port=self.db_port,
                            user=self.db_user,
                            password=self.db_pass,
                            database=self.db_name
                        )
                        cursor = conn.cursor()
                        cursor.execute("DELETE FROM employee_dtl WHERE emp_id = %s", (emp_id,))
                        conn.commit()
                        cursor.close()
                        conn.close()
                        load_employee_data()
                        messagebox.showinfo("Deleted", f"Employee ID {emp_id} deleted successfully.")
                    except mysql.connector.Error as err:
                        messagebox.showerror("Database Error", f"Error: {err}")

                # Add row/column weight for resizing behavior
                sub_tab.grid_rowconfigure(1, weight=1)
                sub_tab.grid_columnconfigure(0, weight=1)

                delete_btn = tk.Button(sub_tab, text="Delete Selected Employee", font=("Arial", 11, "bold"),bg="#ff4d4d", fg="white", command=delete_selected_employee)
                delete_btn.grid(row=2, column=0, columnspan=2, pady=10)

                refresh_btn_ed = tk.Button(sub_tab, text="Refresh Employee List", font=("Arial", 11, "bold"),bg="#2196F3", fg="white", command=load_employee_data)
                refresh_btn_ed.grid(row=3, column=0, columnspan=2, pady=5)

                load_employee_data()

            # --- Add New Employee Tab ---
            elif sub_tab_name == "Add New Employee":

                fields = {
                    "Full Name": None,
                    "Address": None,
                    "Nationality": None,
                    "National ID No": None,
                    "National ID Type": None
                }

                entries = {}
                row = 0

                for label_text in fields:
                    label = tk.Label(sub_tab, text=label_text, font=("Arial", 11), bg="white")
                    label.grid(row=row, column=0, sticky="w", padx=10, pady=5)
                    entry = tk.Entry(sub_tab, font=("Arial", 11), width=30)
                    entry.grid(row=row, column=1, padx=10, pady=5)
                    entries[label_text] = entry
                    row += 1

                # Date of Birth
                tk.Label(sub_tab, text="Date of Birth (YYYY-MM-DD)", font=("Arial", 11), bg="white").grid(row=row,column=0,sticky="w",padx=10,pady=5)
                dob_entry = DateEntry(sub_tab, font=("Arial", 11), width=28, background='darkblue', foreground='white',
                                      date_pattern='yyyy-mm-dd')
                dob_entry.grid(row=row, column=1, padx=10, pady=5)
                row += 1

                # Join Date
                tk.Label(sub_tab, text="Join Date (YYYY-MM-DD)", font=("Arial", 11), bg="white").grid(row=row, column=0,sticky="w",padx=10, pady=5)
                join_entry = DateEntry(sub_tab, font=("Arial", 11), width=28, background='darkblue', foreground='white',
                                       date_pattern='yyyy-mm-dd')
                join_entry.grid(row=row, column=1, padx=10, pady=5)
                row += 1

                # Position Dropdown
                tk.Label(sub_tab, text="Position", font=("Arial", 11), bg="white").grid(row=row, column=0, sticky="w",padx=10, pady=5)
                position_combo = ttk.Combobox(sub_tab, font=("Arial", 11), width=28, state="readonly")
                position_combo.grid(row=row, column=1, padx=10, pady=5)
                row += 1

                # Department Dropdown
                tk.Label(sub_tab, text="Department", font=("Arial", 11), bg="white").grid(row=row, column=0, sticky="w",padx=10, pady=5)
                dept_combo = ttk.Combobox(sub_tab, font=("Arial", 11), width=28, state="readonly")
                dept_combo.grid(row=row, column=1, padx=10, pady=5)
                row += 1

                # Load departments and positions from DB
                departments = []
                positions = []
                try:
                    conn = mysql.connector.connect(
                        host=self.db_host,
                        port=self.db_port,
                        user=self.db_user,
                        password=self.db_pass,
                        database=self.db_name
                    )
                    cursor = conn.cursor()

                    # Load departments
                    cursor.execute("SELECT dept_id, dept_name FROM dept_dtl")
                    departments = cursor.fetchall()
                    dept_combo['values'] = [f"{d[0]} - {d[1]}" for d in departments]

                    # Load positions
                    # cursor.execute("SELECT position_nm FROM position_dtl")
                    cursor.execute("SELECT position_id, position_nm FROM position_dtl")
                    # positions = [row[0] for row in cursor.fetchall()]
                    positions = cursor.fetchall()  # this gives a list of tuples like [(1, 'Manager'), (2, 'Nurse')]
                    # position_combo['values'] = positions

                    # Populate dropdown
                    position_combo['values'] = [f"{p[0]} - {p[1]}" for p in positions]

                    cursor.close()
                    conn.close()
                except mysql.connector.Error as err:
                    messagebox.showerror("Database Error", f"Error loading data: {err}")

                def submit_employee():
                    data = {k: e.get() for k, e in entries.items()}
                    # dept_combo['values'] = [f"{d[0]} - {d[1]}" for d in departments]
                    dept_combo.current(0)  # Auto-select the first item (optional)
                    position_combo.current(0)  # ✅ Fix: Auto-select first position
                    data["Date of Birth"] = dob_entry.get()
                    data["Join Date"] = join_entry.get()
                    position_val = position_combo.get()
                    dept_val = dept_combo.get()
                    print(f"DEBUG: dept_val = '{dept_val}'")
                    print(f"DEBUG: position_val = '{position_val}'")

                    def on_position_selected(event):
                        print(f"Position selected: {position_combo.get()}")

                    position_combo.bind("<<ComboboxSelected>>", on_position_selected)

                    def on_dept_selected(event):
                        print(f"Dept selected: {dept_combo.get()}")

                    dept_combo.bind("<<ComboboxSelected>>", on_dept_selected)

                    if not dept_val:
                        messagebox.showwarning("Missing Department", "Please select a department.")
                        return
                    if not position_val:
                        messagebox.showwarning("Missing Position", "Please select a position.")
                        return

                    try:
                        dept_id, dept_name = dept_val.split(" - ", 1)
                        position_id, position_nm = position_val.split(" - ", 1)
                    except:
                        messagebox.showerror("Format Error", "Dropdown format is invalid.")
                        return

                    try:
                        conn = mysql.connector.connect(
                            host=self.db_host,
                            port=self.db_port,
                            user=self.db_user,
                            password=self.db_pass,
                            database=self.db_name
                        )
                        cursor = conn.cursor()

                        # Generate new emp_id
                        cursor.execute("SELECT MAX(emp_id) FROM employee_dtl")
                        result = cursor.fetchone()
                        if result[0]:
                            last_id_str = str(result[0])
                            suffix = int(last_id_str[len("1001100000"):])  # remove prefix
                            new_suffix = suffix + 1
                        else:
                            new_suffix = 1

                        new_emp_id = "1001100000" + str(new_suffix)

                        # Extract emp_name from full name
                        full_name = data["Full Name"].strip()
                        emp_name = full_name.split()[0] if full_name else ""

                        # Insert into employee_dtl
                        query = """
                            INSERT INTO employee_dtl 
                            (emp_id, emp_nm, emp_full_nm, emp_position_id, emp_position_nm, date_birth, date_join, address, 
                             emp_nationality, emp_national_id, emp_national_id_typ, emp_dept_id, emp_dept_nm, created_date)
                            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, NOW())
                            """
                        values = (
                            new_emp_id,
                            emp_name,
                            full_name,
                            position_id,
                            position_nm,
                            data["Date of Birth"],
                            data["Join Date"],
                            data["Address"],
                            data["Nationality"],
                            data["National ID No"],
                            data["National ID Type"],
                            dept_id,
                            dept_name
                        )
                        cursor.execute(query, values)
                        conn.commit()
                        cursor.close()
                        conn.close()

                        messagebox.showinfo("Success", f"Employee added successfully! New ID: {new_emp_id}")

                        # Clear form fields
                        for entry in entries.values():
                            entry.delete(0, tk.END)

                        dob_entry.delete(0, tk.END)
                        join_entry.delete(0, tk.END)

                        # Just reset the selected dropdown value (don't clear the list!)
                        position_combo.set('')
                        dept_combo.set('')
                        position_combo['values'] = []
                        dept_combo['values'] = []

                        # Optional: Set focus back to Full Name
                        entries["Full Name"].focus_set()


                    except mysql.connector.Error as err:
                        messagebox.showerror("Database Error", f"Error: {err}")

                submit_btn = tk.Button(sub_tab, text="Submit", font=("Arial", 11, "bold"), bg="#4CAF50", fg="white",command=submit_employee)
                submit_btn.grid(row=row, columnspan=2, pady=15)

            # --- Add New Employee Tab ---
            elif sub_tab_name == "Edit Employee Data":
                edit_entries = {}
                row = 0

                tk.Label(sub_tab, text="Select Employee (Full Name)", font=("Arial", 11), bg="white").grid(row=row, column=0, sticky="w", padx=10, pady=5)
                employee_combo = ttk.Combobox(sub_tab, font=("Arial", 11), width=28, state="readonly")
                employee_combo.grid(row=row, column=1, padx=10, pady=5)
                row += 1

                # Load employee full names
                try:
                    conn = mysql.connector.connect(
                        host=self.db_host,
                        port=self.db_port,
                        user=self.db_user,
                        password=self.db_pass,
                        database=self.db_name
                    )
                    cursor = conn.cursor()
                    cursor.execute("SELECT emp_id, emp_full_nm FROM employee_dtl")
                    employees = cursor.fetchall()
                    employee_combo['values'] = [f"{e[0]} - {e[1]}" for e in employees]
                    cursor.close()
                    conn.close()
                except mysql.connector.Error as err:
                    messagebox.showerror("Database Error", f"Error: {err}")

                # Form fields
                fields = {
                    "Full Name": None,
                    "Address": None,
                    "Nationality": None,
                    "National ID No": None,
                    "National ID Type": None
                }

                for label_text in fields:
                    label = tk.Label(sub_tab, text=label_text, font=("Arial", 11), bg="white")
                    label.grid(row=row, column=0, sticky="w", padx=10, pady=5)
                    entry = tk.Entry(sub_tab, font=("Arial", 11), width=30)
                    entry.grid(row=row, column=1, padx=10, pady=5)
                    edit_entries[label_text] = entry
                    row += 1

                # Date fields
                tk.Label(sub_tab, text="Date of Birth (YYYY-MM-DD)", font=("Arial", 11), bg="white").grid(row=row, column=0, sticky="w", padx=10, pady=5)
                dob_entry = DateEntry(sub_tab, font=("Arial", 11), width=28, background='darkblue', foreground='white', date_pattern='yyyy-mm-dd')
                dob_entry.grid(row=row, column=1, padx=10, pady=5)
                row += 1

                tk.Label(sub_tab, text="Join Date (YYYY-MM-DD)", font=("Arial", 11), bg="white").grid(row=row, column=0, sticky="w", padx=10, pady=5)
                join_entry = DateEntry(sub_tab, font=("Arial", 11), width=28, background='darkblue', foreground='white', date_pattern='yyyy-mm-dd')
                join_entry.grid(row=row, column=1, padx=10, pady=5)
                row += 1

                # Position and Department dropdowns
                tk.Label(sub_tab, text="Position", font=("Arial", 11), bg="white").grid(row=row, column=0, sticky="w", padx=10, pady=5)
                position_combo = ttk.Combobox(sub_tab, font=("Arial", 11), width=28, state="readonly")
                position_combo.grid(row=row, column=1, padx=10, pady=5)
                row += 1

                tk.Label(sub_tab, text="Department", font=("Arial", 11), bg="white").grid(row=row, column=0, sticky="w", padx=10, pady=5)
                dept_combo = ttk.Combobox(sub_tab, font=("Arial", 11), width=28, state="readonly")
                dept_combo.grid(row=row, column=1, padx=10, pady=5)
                row += 1

                # Load departments and positions
                try:
                    conn = mysql.connector.connect(
                        host=self.db_host,
                        port=self.db_port,
                        user=self.db_user,
                        password=self.db_pass,
                        database=self.db_name
                    )
                    cursor = conn.cursor()
                    cursor.execute("SELECT dept_id, dept_name FROM dept_dtl")
                    departments = cursor.fetchall()
                    dept_combo['values'] = [f"{d[0]} - {d[1]}" for d in departments]

                    cursor.execute("SELECT position_id, position_nm FROM position_dtl")
                    positions = cursor.fetchall()
                    position_combo['values'] = [f"{p[0]} - {p[1]}" for p in positions]

                    cursor.close()
                    conn.close()
                except mysql.connector.Error as err:
                    messagebox.showerror("Database Error", f"Error: {err}")

                # Populate form on selection
                def populate_employee_data(event):
                    selected = employee_combo.get()
                    if not selected:
                        return
                    emp_id = selected.split(" - ")[0]
                    try:
                        conn = mysql.connector.connect(
                            host=self.db_host,
                            port=self.db_port,
                            user=self.db_user,
                            password=self.db_pass,
                            database=self.db_name
                        )
                        cursor = conn.cursor()
                        cursor.execute("""
                            SELECT emp_full_nm, address, emp_nationality, emp_national_id, emp_national_id_typ,
                                   date_birth, date_join, emp_position_id, emp_position_nm, emp_dept_id, emp_dept_nm
                            FROM employee_dtl WHERE emp_id = %s
                        """, (emp_id,))
                        result = cursor.fetchone()
                        if result:
                            (full_nm, addr, nat, nid, nid_typ, dob, join_dt,
                             pos_id, pos_nm, dept_id, dept_nm) = result
                            edit_entries["Full Name"].delete(0, tk.END)
                            edit_entries["Full Name"].insert(0, full_nm)
                            edit_entries["Address"].delete(0, tk.END)
                            edit_entries["Address"].insert(0, addr)
                            edit_entries["Nationality"].delete(0, tk.END)
                            edit_entries["Nationality"].insert(0, nat)
                            edit_entries["National ID No"].delete(0, tk.END)
                            edit_entries["National ID No"].insert(0, nid)
                            edit_entries["National ID Type"].delete(0, tk.END)
                            edit_entries["National ID Type"].insert(0, nid_typ)
                            dob_entry.set_date(dob)
                            join_entry.set_date(join_dt)
                            position_combo.set(f"{pos_id} - {pos_nm}")
                            dept_combo.set(f"{dept_id} - {dept_nm}")
                        cursor.close()
                        conn.close()
                    except mysql.connector.Error as err:
                        messagebox.showerror("Database Error", f"Error: {err}")

                employee_combo.bind("<<ComboboxSelected>>", populate_employee_data)

                # Submit updates
                def update_employee():
                    selected = employee_combo.get()
                    if not selected:
                        messagebox.showwarning("No Selection", "Please select an employee to update.")
                        return

                    emp_id = selected.split(" - ")[0]
                    full_name = edit_entries["Full Name"].get().strip()
                    emp_name = full_name.split()[0] if full_name else ""
                    addr = edit_entries["Address"].get()
                    nat = edit_entries["Nationality"].get()
                    nid = edit_entries["National ID No"].get()
                    nid_typ = edit_entries["National ID Type"].get()
                    dob = dob_entry.get()
                    join_dt = join_entry.get()

                    try:
                        dept_id, dept_name = dept_combo.get().split(" - ", 1)
                        position_id, position_nm = position_combo.get().split(" - ", 1)
                    except:
                        messagebox.showerror("Dropdown Error", "Invalid format in dropdowns.")
                        return

                    try:
                        conn = mysql.connector.connect(
                            host=self.db_host,
                            port=self.db_port,
                            user=self.db_user,
                            password=self.db_pass,
                            database=self.db_name
                        )
                        cursor = conn.cursor()
                        update_query = """
                            UPDATE employee_dtl
                            SET emp_nm=%s, emp_full_nm=%s, emp_position_id=%s, emp_position_nm=%s,
                                date_birth=%s, date_join=%s, address=%s, emp_nationality=%s,
                                emp_national_id=%s, emp_national_id_typ=%s, emp_dept_id=%s, emp_dept_nm=%s
                            WHERE emp_id=%s
                        """
                        cursor.execute(update_query, (
                            emp_name, full_name, position_id, position_nm,
                            dob, join_dt, addr, nat, nid, nid_typ,
                            dept_id, dept_name, emp_id
                        ))
                        conn.commit()
                        cursor.close()
                        conn.close()
                        messagebox.showinfo("Success", f"Employee ID {emp_id} updated successfully.")
                    except mysql.connector.Error as err:
                        messagebox.showerror("Database Error", f"Error: {err}")

                update_btn = tk.Button(sub_tab, text="Update Employee", font=("Arial", 11, "bold"), bg="#2196F3", fg="white", command=update_employee)
                update_btn.grid(row=row, columnspan=2, pady=15)

            # --- Attendance & Leave Tab ---
            elif sub_tab_name == "Attendance & Leave Management":
                # -- Create an inner notebook --
                inner_notebook = ttk.Notebook(sub_tab)
                # put it in row=1, col=0, spanning 2 columns, sticky in all directions
                inner_notebook.grid(row=1, column=0, columnspan=2, sticky="nsew", padx=10, pady=10)

                # allow row 1 and column 0 to expand
                sub_tab.grid_rowconfigure(1, weight=1)
                sub_tab.grid_columnconfigure(0, weight=1)

                # now define your four sub-frames
                tab_history = tk.Frame(inner_notebook, bg="white")
                tab_edit_att = tk.Frame(inner_notebook, bg="white")
                tab_add_att = tk.Frame(inner_notebook, bg="white")
                tab_leave_list = tk.Frame(inner_notebook, bg="white")
                tab_leave_request = tk.Frame(inner_notebook, bg="white")

                inner_notebook.add(tab_history, text="Attendance History")
                inner_notebook.add(tab_edit_att, text="Edit Attendance")
                inner_notebook.add(tab_add_att, text="Add Attendance")
                inner_notebook.add(tab_leave_list, text="Employee Leave List")
                inner_notebook.add(tab_leave_request, text="Employee Leave Request")


                # --- Attendance History content ---
                tk.Label(tab_history, text="Attendance History",
                         font=("Arial", 13, "bold"), bg="white") \
                    .grid(row=0, column=0, pady=10, padx=10, sticky="w")

                columns = ("ID", "Name", "Check In", "Check Out", "Date")
                tree_att = ttk.Treeview(tab_history, columns=columns, show="headings", height=20)
                for c in columns:
                    tree_att.heading(c, text=c)
                    tree_att.column(c, anchor="center", width=130)

                # grid it and let it expand
                tree_att.grid(row=1, column=0, sticky="nsew", padx=20, pady=10)
                tab_history.grid_rowconfigure(1, weight=1)
                tab_history.grid_columnconfigure(0, weight=1)

                def format_box(v):
                    return "✓" if str(v) == "1" else ("✗" if str(v) == "0" else "-")

                def load_attendance_data():
                    for iid in tree_att.get_children():
                        tree_att.delete(iid)
                    try:
                        conn = mysql.connector.connect(
                            host=self.db_host, port=self.db_port,
                            user=self.db_user, password=self.db_pass,
                            database=self.db_name
                        )
                        cursor = conn.cursor()
                        cursor.execute("SELECT emp_id, emp_nm, emp_in, emp_out, date_log "
                                       "FROM employee_att ORDER BY date_log DESC")
                        for emp_id, emp_nm, emp_in, emp_out, date_log in cursor:
                            tree_att.insert("", "end",values=(emp_id, emp_nm,format_box(emp_in),format_box(emp_out),date_log))
                        cursor.close()
                        conn.close()
                    except mysql.connector.Error as err:
                        messagebox.showerror("Database Error", f"Error: {err}")

                load_attendance_data()

                tk.Button(tab_history, text="Refresh", command=load_attendance_data,bg="#4CAF50", fg="white", font=("Arial", 10, "bold")) \
                    .grid(row=2, column=0, sticky="w", padx=20, pady=10)

                # --- Other sub-tabs (tab_edit, tab_leave_list, tab_leave_request) can be set up similarly ---
                # You can now populate `tab_edit`, `tab_leave_list`, and `tab_leave_request` similarly as needed.

                # --- Edit Attendance content ---


                # --- Employee Leave List content ---
                # --- Employee Leave Request content ---
                # --- Add Attendance content ---

        # --- Administration Management Tab ---
        admin_tab = tk.Frame(notebook, bg="white")
        notebook.add(admin_tab, text="Administration Management")

        admin_notebook = ttk.Notebook(admin_tab)
        admin_notebook.pack(expand=True, fill="both", padx=10, pady=10)

        admin_sections = {
            "Benefits Administration": "🎁 Handle insurance, health plans, allowances, and other perks.",
            "Disciplinary Actions": "⚠️ Record and manage employee warnings, violations, and resolutions.",
            "HR Policies & Documents": "📑 Store policies, employee handbooks, and contracts."
        }

        for sub_tab_name, sub_desc in admin_sections.items():
            sub_tab = tk.Frame(admin_notebook, bg="white")
            admin_notebook.add(sub_tab, text=sub_tab_name)
            label = tk.Label(sub_tab, text=sub_desc, font=("Arial", 13), bg="white", anchor="w", justify="left",wraplength=800)
            label.pack(pady=20, padx=20)

    def show_management_tabs(self):
        from tkinter import ttk

        # Custom notebook style
        style = ttk.Style()
        style.theme_use('default')

        style.configure("TNotebook.Tab", padding=[20, 10], font=("Arial", 11, "bold"),
                        background="#d0d0d0", foreground="#333", borderwidth=1)
        style.map("TNotebook.Tab",
                  background=[("selected", "#4db8ff")],
                  foreground=[("selected", "#000")])

        notebook = ttk.Notebook(self.container, style="TNotebook")
        notebook.pack(expand=True, fill='both', padx=20, pady=10)

        tabs = {
            "Project Report": "📊 View and track the status, milestones, and summaries of ongoing projects.",
            "Client Management": "👥 Manage client relationships, contact details, and communication history.",
            "Contract Management": "📋 Oversee contract lifecycle including creation, approvals, and renewals.",
            "Insurance Management": "🛡️ Handle company insurance policies, claims, and compliance records.",
            "Progress Management": "🗓️ Monitor task progress, team activities, and delivery timelines.",
            "Policy Management": "📚 Manage organizational policies, compliance documents, and internal protocols.",
            "Revenue Management": "💰 Track income streams, financial transactions, and revenue performance.",
            "Profit Management": "📈 Analyze profitability metrics, margins, and financial efficiency insights.",
        }

        for proj_tab_name, placeholder_text in tabs.items():
            tab = tk.Frame(notebook, bg="#ffffff")
            notebook.add(tab, text=proj_tab_name)

            if proj_tab_name == "Project Report":
                tk.Label(tab, text="📊 Project Report", font=("Arial", 16, "bold"), bg="#ffffff").pack(pady=(20, 5))

                content_frame = tk.Frame(tab, bg="#ffffff")
                content_frame.pack(fill="both", expand=True, padx=20, pady=10)

                left_frame = tk.Frame(content_frame, width=300, bg="#f7f7f7", relief="solid", bd=1)
                left_frame.pack(side="left", fill="y", padx=(0, 10), pady=10)
                tk.Label(left_frame, text="📁 Project List", font=("Arial", 12, "bold"), bg="#f7f7f7").pack(pady=10)

                project_listbox = tk.Listbox(left_frame, font=("Arial", 11))
                project_listbox.pack(fill="both", expand=True, padx=10, pady=5)

                right_frame = tk.Frame(content_frame, bg="#ffffff", relief="solid", bd=1)
                right_frame.pack(side="left", fill="both", expand=True, pady=10)
                tk.Label(right_frame, text="📝 Project Details", font=("Arial", 12, "bold"), bg="#ffffff").pack(pady=10)

                form_frame = tk.Frame(right_frame, bg="#ffffff")
                form_frame.pack(padx=20, pady=5, anchor="nw")

                labels = [
                    ("Project ID", "proj_id"), ("Customer ID", "cust_id"), ("Customer name", "cust_nm"),
                    ("Contract amount total", "contr_amount_tot"), ("Contract currency", "contr_currency"),
                    ("Contract period (weeks)", "contr_period"), ("Contract performance", "contr_performance"),
                    ("Contract insurance ID", "contr_insurance_id"), ("Contract insurance Name", "contr_insurance_nm"),
                    ("Contract details ID", "contr_details_id"), ("Estimated cost", "est_cost"),
                    ("Estimated profit amount", "est_profit_amount"),
                    ("Estimated profit percentage", "est_profit_percentage"),
                    ("Actual progress ID", "actual_progress_id"), ("Revenue recognition ID", "rev_recognition_id"),
                    ("Total cost incurred ID", "tot_cost_incurred_id"),
                    ("Profit attributable ID", "profit_attributable_id"),
                    ("Progress billing ID", "progress_billing_id"), ("Retention SUM ID", "retention_sum_id"),
                    ("Total progress billing ID", "tot_progress_billing_id"),
                    ("Work in progress ID", "work_in_progress_id"),
                    ("Project status", "proj_sts"), ("Project created", "created_date")
                ]

                detail_vars = {}
                for idx, (label_text, col_name) in enumerate(labels):
                    tk.Label(form_frame, text=label_text + ":", font=("Arial", 10, "bold"), bg="#ffffff").grid(row=idx,
                                                                                                               column=0,
                                                                                                               sticky="w",
                                                                                                               pady=2)
                    var = tk.StringVar()
                    tk.Label(form_frame, textvariable=var, font=("Arial", 10), bg="#ffffff").grid(row=idx, column=1,
                                                                                                  sticky="w", pady=2)
                    detail_vars[col_name] = var

                def load_projects():
                    try:
                        conn = mysql.connector.connect(
                            host=self.db_host,
                            port=int(self.db_port),
                            user=self.db_user,
                            password=self.db_pass,
                            database=self.db_name
                        )
                        cursor = conn.cursor()
                        cursor.execute("SELECT proj_id, cust_nm FROM proj_management_dtl ORDER BY created_date DESC")
                        project_listbox.delete(0, tk.END)
                        for row in cursor.fetchall():
                            project_listbox.insert(tk.END, f"{row[0]} - {row[1]}")
                        cursor.close()
                        conn.close()
                    except Exception as e:
                        messagebox.showerror("Database Error", f"Error loading projects: {str(e)}")

                def load_project_details(event):
                    selection = project_listbox.curselection()
                    if selection:
                        selected_text = project_listbox.get(selection[0])
                        proj_id = selected_text.split(" - ")[0]
                        try:
                            conn = mysql.connector.connect(
                                host=self.db_host,
                                port=int(self.db_port),
                                user=self.db_user,
                                password=self.db_pass,
                                database=self.db_name
                            )
                            cursor = conn.cursor(dictionary=True)
                            cursor.execute("SELECT * FROM proj_management_dtl WHERE proj_id = %s", (proj_id,))
                            row = cursor.fetchone()
                            if row:
                                for col in detail_vars:
                                    detail_vars[col].set(row.get(col, ""))
                            cursor.close()
                            conn.close()
                        except Exception as e:
                            messagebox.showerror("Database Error", f"Error loading details: {str(e)}")

                project_listbox.bind("<<ListboxSelect>>", load_project_details)

                def print_pdf():
                    from fpdf import FPDF
                    pdf = FPDF()
                    pdf.add_page()
                    pdf.set_font("Arial", "B", 14)
                    pdf.cell(0, 10, "Project Report", ln=True, align='C')
                    pdf.ln(10)
                    pdf.set_font("Arial", size=10)
                    for label_text, col_name in labels:
                        value = detail_vars[col_name].get()
                        pdf.cell(60, 8, label_text, border=1)
                        pdf.cell(0, 8, value, border=1, ln=True)
                    try:
                        pdf.output("project_report.pdf")
                        messagebox.showinfo("Success", "PDF report saved as 'project_report.pdf'")
                    except Exception as e:
                        messagebox.showerror("PDF Error", f"Error saving PDF: {str(e)}")

                tk.Button(right_frame, text="🖨️ Print PDF", font=("Arial", 11), bg="#4caf50", fg="white",
                          command=print_pdf).pack(pady=10)
                load_projects()
                # Custom widgets like charts or reports table can be added here

            elif proj_tab_name == "Client Management":
                tk.Label(tab, text="👥 Client Management", font=("Arial", 16, "bold"), bg="#ffffff").pack(pady=(20, 5))
                tk.Label(tab, text="Search, view, and update client profiles and interactions.",
                         font=("Arial", 12), bg="#ffffff").pack(pady=5)
                # Example: You can add client list, search entry, etc.

            elif proj_tab_name == "Profit Management":
                tk.Label(tab, text="📈 Profit Management", font=("Arial", 16, "bold"), bg="#ffffff").pack(pady=(20, 5))
                tk.Label(tab, text="Review profit margins, trends, and cost-efficiency analysis.",
                         font=("Arial", 12), bg="#ffffff").pack(pady=5)
                # Later you might want to add charts, filter buttons, or export options

            else:
                # Default placeholder for other tabs
                label = tk.Label(tab, text=placeholder_text, font=("Arial", 14), bg="#ffffff",
                                 anchor="w", justify="left", wraplength=800)
                label.pack(pady=20, padx=20)

    def show_product_management_tabs(self):
        from tkinter import ttk

        # Custom notebook style
        style = ttk.Style()
        style.theme_use('default')

        style.configure("TNotebook.Tab", padding=[20, 10], font=("Arial", 11, "bold"),
                        background="#d0d0d0", foreground="#333", borderwidth=1)
        style.map("TNotebook.Tab",
                  background=[("selected", "#4db8ff")],
                  foreground=[("selected", "#000")])

        notebook = ttk.Notebook(self.container, style="TNotebook")
        notebook.pack(expand=True, fill='both', padx=20, pady=10)

        tabs = {
            "Product List": "📋 View all registered products with details like name, SKU, category, and status.",
            "Add New Product": "➕ Enter product information including name, description, pricing, and inventory levels.",
            "Edit Product": "✏️ Modify existing product details, update availability, or change specifications.",
            "Remove Product": "🗑️ Safely remove discontinued or obsolete products from the system.",
            "Categories & Tags": "🏷️ Manage product categories, tags, and attributes for better classification.",
            "Inventory Control": "📦 Monitor and update product stock levels and restocking alerts.",
            "Supplier Assignment": "🚚 Link products to suppliers, track purchase history and lead times.",
            "Product Media": "🖼️ Upload and manage product images, documents, or related media files.",
            "Pricing Management": "💲 Configure base prices, discounts, and promotional rates for products.",
            "Product Reports": "📊 Analyze sales, inventory trends, and product performance over time."
        }

        for tab_name, placeholder_text in tabs.items():
            tab = tk.Frame(notebook, bg="#ffffff")
            notebook.add(tab, text=tab_name)

            label = tk.Label(tab, text=placeholder_text, font=("Arial", 14), bg="#ffffff",anchor="w", justify="left", wraplength=800)
            label.pack(pady=20, padx=20)

    def show_order_history(self):
        from tkinter import ttk
        from tkcalendar import DateEntry
        import datetime

        for widget in self.container.winfo_children():
            widget.destroy()

        tk.Label(self.container, text="📜 Order History", font=("Arial", 18, "bold")).pack(pady=10)

        filter_frame = tk.Frame(self.container, bg="white")
        filter_frame.pack(pady=10)

        tk.Label(filter_frame, text="Start Date:", bg="white").grid(row=0, column=0, padx=5)
        start_date = DateEntry(filter_frame, date_pattern="yyyy-mm-dd", width=12)
        start_date.set_date(datetime.date.today() - datetime.timedelta(days=7))
        start_date.grid(row=0, column=1, padx=5)

        tk.Label(filter_frame, text="End Date:", bg="white").grid(row=0, column=2, padx=5)
        end_date = DateEntry(filter_frame, date_pattern="yyyy-mm-dd", width=12)
        end_date.set_date(datetime.date.today())
        end_date.grid(row=0, column=3, padx=5)

        filter_btn = tk.Button(filter_frame, text="🔍 Filter", bg="#4CAF50", fg="white", font=("Arial", 10, "bold"))
        filter_btn.grid(row=0, column=4, padx=10)

        table_frame = tk.Frame(self.container)
        table_frame.pack(fill="both", expand=True, padx=20, pady=10)

        columns = ("Order ID", "Customer", "Item", "Service", "Amount", "Unit", "Payment Date", "Order Date")
        tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=20)
        tree.pack(side="left", fill="both", expand=True)

        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, anchor="w")

        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=tree.yview)
        scrollbar.pack(side="right", fill="y")
        tree.configure(yscrollcommand=scrollbar.set)

        def load_data():
            tree.delete(*tree.get_children())

            try:
                conn = mysql.connector.connect(
                    host=self.db_host,
                    port=self.db_port,
                    user=self.db_user,
                    password=self.db_pass,
                    database=self.db_name
                )
                cursor = conn.cursor()

                cursor.execute("""
                    SELECT order_id, order_cus_nm, order_item_nm, order_service_nm, 
                           order_amount, order_unit, order_ex_payment, order_date
                    FROM order_dtl
                    WHERE order_date BETWEEN %s AND %s
                    ORDER BY order_date DESC
                """, (start_date.get(), end_date.get()))
                rows = cursor.fetchall()

                cursor.close()
                conn.close()

                for row in rows:
                    tree.insert("", "end", values=row)

            except mysql.connector.Error as err:
                messagebox.showerror("Database Error", f"An error occurred:\n{err}")

        filter_btn.config(command=load_data)

        # 🔄 Refresh button
        refresh_btn = tk.Button(self.container, text="🔄 Refresh Data", command=load_data, bg="#2196F3", fg="white",font=("Arial", 11, "bold"))
        refresh_btn.pack(pady=10)

        # Initial load
        load_data()

    def show_finance_tabs(self):
        import tkinter as tk
        import mysql.connector
        from tkinter import ttk
        from tkinter import messagebox
        from tkcalendar import DateEntry
        from datetime import datetime

        style = ttk.Style()
        style.theme_use('default')
        style.configure("TNotebook.Tab", padding=[20, 10], font=("Arial", 11, "bold"),
                        background="#d0d0d0", foreground="#333", borderwidth=1)
        style.map("TNotebook.Tab",
                  background=[("selected", "#4db8ff")],
                  foreground=[("selected", "#000")])

        notebook = ttk.Notebook(self.container, style="TNotebook")
        notebook.pack(expand=True, fill='both', padx=20, pady=10)
        notebook.update_idletasks()  # force layout update

        tabs = {
            "Revenue Cycle Management": "💸 Manage all steps from patient intake to payment collection.",
            "Buyer Account": "📥 Manage and track the account of buyers",
            "Budgeting & Forecasting": "📊 Plan financials and predict future trends in funding and expenses.",
            "Cost Containment Strategy": "💼 Optimize spending to reduce operational costs.",
            "Reimbursement Models": "🏛️ Analyze payment terms and vendor agreements to optimize reimbursements.",
            "Supplier Account": "📥 Manage and track the account of vendors and service providers.",
            "Financial Reporting": "📑 Generate balance sheets, income statements, and other financial reports.",
            "Audit & Compliance": "🧾 Ensure adherence to regulatory standards and support internal/external audits."
        }

        for tab_name, placeholder_text in tabs.items():
            print("Adding tab:", tab_name)  # <- Add this
            tab = tk.Frame(notebook, bg="#ffffff")
            notebook.add(tab, text=tab_name)
            print(f"Tab '{tab_name}' added.")
            print(f"Added tab: {tab_name}")

            label = tk.Label(tab, text=placeholder_text, font=("Arial", 16), bg="#ffffff", anchor="w", justify="left",
                             wraplength=800)
            label.pack(pady=20, padx=20)

            if tab_name == "Revenue Cycle Management":
                inner_notebook_rcm = ttk.Notebook(tab)
                inner_notebook_rcm.pack(fill="both", expand=True)

                # Revenue Cycle Management Tab
                # rcm_tab = tab  # reuse the already created tab frame

                rcm_sections = {
                    "Key In Order Form": "",  # New form page
                    "Customer Order Tracking": "📦 Dashboard of sales orders with status, customer name, order ID, order amount, and expected payment date.",
                    "Invoicing and Billing": "🧾 Generate and manage invoices. Filter by customer, issue date, or status (Draft, Sent, Paid, Overdue).",
                    "Accounts Payable": "📥 Manage and track outgoing payments to vendors and service providers.",
                    "Accounts Receivable": "📤 Monitor unpaid invoices and outstanding payments. Sort by customer, amount, or due date.",
                    "Payment Collection": "💰 Track incoming payments, reconcile transactions, and manage receipt generation.",
                    "Dispute & Adjustment": "⚖️ Handle payment disputes, log negotiation notes, and update resolution statuses.",
                    "Revenue Analytics": "📊 View charts and summaries of revenue trends, top-paying clients, and collection efficiency.",
                    "Quick Actions": "⚙️ Shortcuts: + Create Invoice, + Log Payment, View Overdue, Export Revenue Report."
                }

                for section_title_rcm, section_text in rcm_sections.items():
                    section_frame_rcm = tk.Frame(inner_notebook_rcm, bg="white")
                    inner_notebook_rcm.add(section_frame_rcm, text=section_title_rcm)

                    if section_title_rcm == "Key In Order Form":
                        # Form layout
                        tk.Label(section_frame_rcm, text="Customer Name").grid(row=0, column=0, sticky="e", padx=10,pady=5)
                        customer_entry = tk.Entry(section_frame_rcm)
                        customer_entry.grid(row=0, column=1, padx=10, pady=5)

                        tk.Label(section_frame_rcm, text="Item ID").grid(row=1, column=0, sticky="e", padx=10, pady=5)
                        item_id_entry = tk.Entry(section_frame_rcm)
                        item_id_entry.grid(row=1, column=1, padx=10, pady=5)

                        tk.Label(section_frame_rcm, text="Item Name").grid(row=2, column=0, sticky="e", padx=10, pady=5)
                        item_name_entry = tk.Entry(section_frame_rcm)
                        item_name_entry.grid(row=2, column=1, padx=10, pady=5)

                        tk.Label(section_frame_rcm, text="Amount").grid(row=3, column=0, sticky="e", padx=10, pady=5)
                        amount_entry = tk.Entry(section_frame_rcm)
                        amount_entry.grid(row=3, column=1, padx=10, pady=5)

                        def validate_numeric_input(P):
                            return P.isdigit() or P == ""

                        vcmd = section_frame_rcm.register(validate_numeric_input)
                        amount_entry.config(validate="key", validatecommand=(vcmd, '%P'))

                        tk.Label(section_frame_rcm, text="Unit").grid(row=4, column=0, sticky="e", padx=10, pady=5)
                        unit_entry = tk.Entry(section_frame_rcm)
                        unit_entry.grid(row=4, column=1, padx=10, pady=5)

                        tk.Label(section_frame_rcm, text="Expected Payment Date").grid(row=5, column=0, sticky="e",padx=10,pady=5)
                        expected_payment = DateEntry(section_frame_rcm, width=16, background='darkblue',foreground='white',date_pattern='yyyy-mm-dd')
                        expected_payment.grid(row=5, column=1, padx=10, pady=5)
                        expected_payment.set_date(datetime.today())

                        tk.Label(section_frame_rcm, text="Order Date").grid(row=6, column=0, sticky="e", padx=10,pady=5)
                        order_date_widget = DateEntry(section_frame_rcm, width=16, background='darkblue',foreground='white',date_pattern='yyyy-mm-dd')
                        order_date_widget.grid(row=6, column=1, padx=10, pady=5)
                        order_date_widget.set_date(datetime.today())

                        confirmation_label = tk.Label(section_frame_rcm, text="", fg="green", bg="white")
                        confirmation_label.grid(row=8, column=0, columnspan=2)

                        def submit_order():
                            if not customer_entry.get().strip():
                                messagebox.showwarning("Missing Data", "Customer Name is required.")
                                return

                            try:
                                conn = mysql.connector.connect(
                                    host=self.db_host,
                                    port=self.db_port,
                                    user=self.db_user,
                                    password=self.db_pass,
                                    database=self.db_name
                                )
                                cursor = conn.cursor()

                                today_str = datetime.now().strftime('%Y%m%d')
                                cursor.execute("SELECT MAX(order_id) FROM order_dtl WHERE order_id LIKE %s",
                                               (today_str + '%',))
                                max_id = cursor.fetchone()[0]

                                if max_id:
                                    max_id_str = str(max_id)
                                    next_suffix = int(max_id_str[-2:]) + 1
                                else:
                                    next_suffix = 1
                                new_order_id = f"{today_str}{next_suffix:02d}"

                                cursor.execute("""
                                    INSERT INTO order_dtl (
                                        order_id, order_cus_nm, order_item_id, order_item_nm,
                                        order_amount, order_unit, order_ex_payment, order_date
                                    ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                                """, (
                                    new_order_id,
                                    customer_entry.get(),
                                    item_id_entry.get(),
                                    item_name_entry.get(),
                                    amount_entry.get(),
                                    unit_entry.get(),
                                    expected_payment.get(),
                                    order_date_widget.get_date().strftime('%Y-%m-%d')
                                ))

                                conn.commit()
                                cursor.close()
                                conn.close()

                                confirmation_label.config(text=f"Order {new_order_id} submitted successfully!")
                                clear_form()

                            except mysql.connector.Error as err:
                                messagebox.showerror("Database Error", f"Failed to submit order:\n{err}")

                        def clear_form():
                            customer_entry.delete(0, tk.END)
                            item_id_entry.delete(0, tk.END)
                            item_name_entry.delete(0, tk.END)
                            amount_entry.delete(0, tk.END)
                            unit_entry.delete(0, tk.END)
                            expected_payment.set_date(datetime.today())
                            order_date_widget.set_date(datetime.today())

                        submit_btn = tk.Button(section_frame_rcm, text="Submit Order", command=submit_order,
                                               bg="#4CAF50",
                                               fg="white", font=("Arial", 12, "bold"))
                        submit_btn.grid(row=7, column=0, columnspan=2, pady=10)

                    elif section_title_rcm == "Customer Order Tracking":
                        # Create Treeview with scrollbar
                        columns = ("order_id", "order_cus_nm", "order_item_id", "order_item_nm",
                                   "order_amount", "order_unit", "order_ex_payment", "order_date")

                        tree_frame = tk.Frame(section_frame_rcm, bg="white")
                        tree_frame.pack(fill="both", expand=True, padx=10, pady=10)

                        tree_scroll = tk.Scrollbar(tree_frame)
                        tree_scroll.pack(side="right", fill="y")

                        tree = ttk.Treeview(tree_frame, columns=columns, show="headings",
                                            yscrollcommand=tree_scroll.set)
                        tree.pack(fill="both", expand=True)

                        tree_scroll.config(command=tree.yview)

                        # Define column headings
                        for col in columns:
                            tree.heading(col, text=col.replace("_", " ").title())
                            tree.column(col, anchor="center", width=120)

                        def load_order_data():
                            try:
                                conn = mysql.connector.connect(
                                    host=self.db_host,
                                    port=self.db_port,
                                    user=self.db_user,
                                    password=self.db_pass,
                                    database=self.db_name
                                )
                                cursor = conn.cursor()
                                cursor.execute("SELECT * FROM order_dtl ORDER BY order_date DESC")
                                rows = cursor.fetchall()

                                # Clear previous data
                                for i in tree.get_children():
                                    tree.delete(i)

                                # Insert new data
                                for row in rows:
                                    tree.insert("", "end", values=row)

                                cursor.close()
                                conn.close()

                            except mysql.connector.Error as err:
                                messagebox.showerror("Database Error", f"Failed to fetch data:\n{err}")

                        refresh_btn = tk.Button(section_frame_rcm, text="Refresh Orders", command=load_order_data,
                                                bg="#2196F3", fg="white", font=("Arial", 12, "bold"))
                        refresh_btn.pack(pady=10)

                        # Load data when the tab is opened
                        load_order_data()

                    else:
                        # For other sections, simply add the label
                        label = tk.Label(section_frame_rcm, text=section_text, font=("Arial", 14), wraplength=800,
                                         justify="left", bg="white")
                        label.pack(padx=20, pady=20)

            elif tab_name == "Buyer Account":
                inner_notebook_buyer = ttk.Notebook(tab)
                inner_notebook_buyer.pack(fill="both", expand=True)

                buyer_sections = {
                    "Add New Buyer": "📥 Manage new buyer.",
                    "Buyer List": "🧾 Manage available buyer on the system",
                    "Buyer Wallet": "🧾 Manage buyer balance on the system",
                }

                # Buyer Account
                # buyer_tab = tab  # reuse the already created tab frame

                for section_title_buyer, section_text in buyer_sections.items():
                    section_frame_buyer = tk.Frame(inner_notebook_buyer, bg="white")
                    inner_notebook_buyer.add(section_frame_buyer, text=section_title_buyer)

                    if section_title_buyer == "Add New Buyer":
                        tk.Label(section_frame_buyer, text="Buyer Name:", bg="#ffffff", font=("Arial", 12)).grid(row=0,column=0,padx=10,pady=10,sticky="w")
                        buyer_name_entry = tk.Entry(section_frame_buyer, font=("Arial", 12))
                        buyer_name_entry.grid(row=0, column=1, padx=10, pady=10)

                        tk.Label(section_frame_buyer, text="Buyer Type:", bg="#ffffff", font=("Arial", 12)).grid(row=1,column=0,padx=10,pady=10,sticky="w")
                        buyer_type_var = tk.StringVar()
                        buyer_type_dropdown = ttk.Combobox(section_frame_buyer, textvariable=buyer_type_var,
                                                           font=("Arial", 12), state="readonly")
                        buyer_type_dropdown['values'] = ("Company", "Personal")
                        buyer_type_dropdown.current(0)  # default to "Company"
                        buyer_type_dropdown.grid(row=1, column=1, padx=10, pady=10)

                        tk.Label(section_frame_buyer, text="Buyer Description:", bg="#ffffff", font=("Arial", 12)).grid(
                            row=3, column=0, padx=10, pady=10, sticky="w")
                        buyer_desc_entry = tk.Entry(section_frame_buyer, font=("Arial", 12))
                        buyer_desc_entry.grid(row=3, column=1, padx=10, pady=10)

                        tk.Label(section_frame_buyer, text="Buyer Address:", bg="#ffffff", font=("Arial", 12)).grid(
                            row=2, column=0, padx=10, pady=10, sticky="w")
                        buyer_address_entry = tk.Entry(section_frame_buyer, font=("Arial", 12))
                        buyer_address_entry.grid(row=2, column=1, padx=10, pady=10)

                        def add_new_buyer():
                            name = buyer_name_entry.get()
                            code = buyer_type_var.get()
                            desc = buyer_desc_entry.get()
                            address = buyer_address_entry.get()

                            if name and code:
                                try:
                                    cursor = self.db.cursor()

                                    # Get the current highest cust_id number
                                    cursor.execute(
                                        "SELECT MAX(CAST(SUBSTRING(cust_id, 4) AS UNSIGNED)) FROM customer_dtl")
                                    result = cursor.fetchone()
                                    next_id_number = (result[0] or 0) + 1
                                    new_cust_id = f"CUS{next_id_number}"

                                    cursor.execute(
                                        "INSERT INTO customer_dtl (cust_id, cust_nm, cust_type, cust_desc, address) VALUES (%s, %s, %s, %s, %s)",
                                        (new_cust_id, name, code, desc, address)
                                    )

                                    self.db.commit()

                                    messagebox.showinfo("Success", f"Buyer added successfully with ID {new_cust_id}")
                                    buyer_name_entry.delete(0, tk.END)
                                    buyer_type_var.set("Company")  # ✅ Proper way to reset the dropdown
                                    buyer_address_entry.delete(0, tk.END)
                                    buyer_desc_entry.delete(0, tk.END)
                                    refresh_buyer_table()

                                except mysql.connector.Error as err:
                                    messagebox.showerror("Database Error", f"Error: {err}")

                            else:
                                messagebox.showwarning("Input Error", "Buyer name and code are required")

                        submit_buyer_btn = tk.Button(section_frame_buyer, text="Add Buyer", command=add_new_buyer,
                                                     bg="#4CAF50", fg="white", font=("Arial", 12, "bold"))
                        submit_buyer_btn.grid(row=4, column=0, columnspan=2, pady=10)

                    elif section_title_buyer == "Buyer List":

                        buyer_table = ttk.Treeview(section_frame_buyer, columns=("ID", "Name", "Code", "Address"),
                                                   show="headings")
                        buyer_table.heading("ID", text="ID")
                        buyer_table.heading("Name", text="Buyer Name")
                        buyer_table.heading("Code", text="Buyer Code")
                        buyer_table.heading("Address", text="Buyer Address")
                        buyer_table.column("ID", width=50)
                        buyer_table.column("Name", width=200)
                        buyer_table.column("Code", width=150)
                        buyer_table.column("Address", width=250)
                        buyer_table.pack(fill="both", expand=True, padx=10, pady=10)

                        import mysql.connector

                        try:
                            self.db = mysql.connector.connect(
                                host=self.db_host,
                                port=self.db_port,
                                user=self.db_user,
                                password=self.db_pass,
                                database=self.db_name
                            )
                            print("✅ Database connected")
                        except mysql.connector.Error as err:
                            print(f"❌ Database connection failed: {err}")
                            self.db = None

                        def refresh_buyer_table():

                            for row in buyer_table.get_children():
                                buyer_table.delete(row)

                            if not self.db:
                                messagebox.showerror("Database Error", "No database connection")
                                return

                            cursor = self.db.cursor()
                            cursor.execute("SELECT cust_id, cust_nm, cust_type, address FROM customer_dtl")

                            for row in cursor.fetchall():
                                buyer_table.insert("", tk.END, values=row)

                            cursor.close()

                        def on_row_select(event):

                            selected = buyer_table.focus()

                            if selected:
                                values = buyer_table.item(selected, "values")
                                buyer_name_entry.delete(0, tk.END)
                                buyer_code_entry.delete(0, tk.END)
                                buyer_address_entry.delete(0, tk.END)
                                buyer_name_entry.insert(0, values[1])
                                buyer_code_entry.insert(0, values[2])
                                buyer_address_entry.insert(0, values[3])

                        buyer_table.bind("<<TreeviewSelect>>", on_row_select)

                        def update_buyer():

                            selected = buyer_table.focus()
                            if not selected:
                                messagebox.showwarning("Selection Error", "Please select a buyer to update.")
                                return

                            values = buyer_table.item(selected, "values")
                            buyer_id = values[0]
                            name = buyer_name_entry.get()
                            code = buyer_code_entry.get()
                            address = buyer_address_entry.get()

                            if name and code:
                                try:
                                    cursor = db.cursor()
                                    cursor.execute(
                                        "UPDATE buyer_dtl SET buyer_name=%s, buyer_code=%s, buyer_address=%s WHERE buyer_id=%s",
                                        (name, code, address, buyer_id)
                                    )
                                    db.commit()
                                    messagebox.showinfo("Success", "Buyer updated successfully")
                                    refresh_buyer_table()

                                except mysql.connector.Error as err:
                                    messagebox.showerror("Database Error", f"Error: {err}")

                            else:
                                messagebox.showwarning("Input Error", "Buyer name and code are required")

                        def delete_buyer():

                            selected = buyer_table.focus()
                            if not selected:
                                messagebox.showwarning("Selection Error", "Please select a buyer to delete.")
                                return

                            values = buyer_table.item(selected, "values")
                            buyer_id = values[0]
                            confirm = messagebox.askyesno("Confirm Delete",
                                                          "Are you sure you want to delete this buyer?")

                            if confirm:

                                try:

                                    cursor = db.cursor()
                                    cursor.execute("DELETE FROM buyer_dtl WHERE buyer_id = %s", (buyer_id,))
                                    db.commit()
                                    messagebox.showinfo("Deleted", "Buyer deleted successfully")
                                    refresh_buyer_table()
                                    buyer_name_entry.delete(0, tk.END)
                                    buyer_code_entry.delete(0, tk.END)
                                    buyer_address_entry.delete(0, tk.END)

                                except mysql.connector.Error as err:

                                    messagebox.showerror("Database Error", f"Error: {err}")

                        btn_frame = tk.Frame(section_frame_buyer, bg="#ffffff")
                        btn_frame.pack(pady=10)
                        edit_btn = tk.Button(btn_frame, text="Edit Buyer", command=update_buyer, bg="#2196F3",
                                             fg="white", font=("Arial", 12, "bold"))
                        edit_btn.grid(row=0, column=0, padx=10)
                        delete_btn = tk.Button(btn_frame, text="Delete Buyer", command=delete_buyer, bg="#f44336",
                                               fg="white", font=("Arial", 12, "bold"))
                        delete_btn.grid(row=0, column=1, padx=10)

                        refresh_buyer_table()

                    elif section_title_buyer == "Buyer Wallet":

                        inner_notebook_bw = ttk.Notebook(section_frame_buyer)
                        inner_notebook_bw.pack(fill="both", expand=True)

                        bw_sections = {
                            "Account Balance": "📊 Monitor Customer Account Balance",
                            "Top Up Balance": "📊 Plan to add balance to specific customer account",
                            "Add New Account Balance": "📋 Add a new account record and initial balance"
                        }

                        for section_title_bw, section_text in bw_sections.items():
                            section_frame_bw = tk.Frame(inner_notebook_bw, bg="white")
                            inner_notebook_bw.add(section_frame_bw, text=section_title_bw)

                            if section_title_bw == "Account Balance":
                                columns = ("cust_id", "cust_nm", "saving_id", "saving_blc", "date_updated")
                                tree_bw = ttk.Treeview(section_frame_bw, columns=columns, show="headings")

                                for col in columns:
                                    tree_bw.heading(col, text=col)
                                    tree_bw.column(col, width=150)
                                tree_bw.pack(fill="both", expand=True, padx=10, pady=10)

                                def load_balance_data():

                                    try:

                                        cursor = self.db.cursor()
                                        cursor.execute("""
                                            SELECT cs.cust_id, cd.cust_nm, cs.saving_id, cs.saving_blc, cs.date_updated 
                                            FROM customer_savings_dtl cs
                                            JOIN customer_dtl cd ON cs.cust_id = cd.cust_id
                                        """)
                                        rows = cursor.fetchall()
                                        for row in tree_bw.get_children():
                                            tree_bw.delete(row)
                                        for row in rows:
                                            tree_bw.insert("", "end", values=row)
                                    except mysql.connector.Error as err:
                                        messagebox.showerror("Database Error", f"Error: {err}")

                                load_balance_data()


                            elif section_title_bw == "Top Up Balance":
                                from datetime import datetime

                                # Customer ID dropdown
                                tk.Label(section_frame_bw, text="Customer ID:", bg="white", font=("Arial", 12)).grid(
                                    row=0, column=0, padx=10, pady=10, sticky="w")
                                cust_id_var = tk.StringVar()
                                cust_id_dropdown = ttk.Combobox(section_frame_bw, textvariable=cust_id_var,
                                                                font=("Arial", 12), state="readonly")
                                cust_id_dropdown.grid(row=0, column=1, padx=10, pady=10)

                                # Customer Name
                                tk.Label(section_frame_bw, text="Customer Name:", bg="white", font=("Arial", 12)).grid(
                                    row=1, column=0, padx=10, pady=10, sticky="w")
                                cust_name_var = tk.StringVar()
                                cust_name_entry = tk.Entry(section_frame_bw, textvariable=cust_name_var,
                                                           font=("Arial", 12), state="readonly")
                                cust_name_entry.grid(row=1, column=1, padx=10, pady=10)

                                # Currency (changed from dropdown to read-only entry)
                                tk.Label(section_frame_bw, text="Currency:", bg="white", font=("Arial", 12)).grid(row=2,
                                                                                                                  column=0,
                                                                                                                  padx=10,
                                                                                                                  pady=10,
                                                                                                                  sticky="w")
                                currency_var = tk.StringVar()
                                currency_entry = tk.Entry(section_frame_bw, textvariable=currency_var,
                                                          font=("Arial", 12), state="readonly")
                                currency_entry.grid(row=2, column=1, padx=10, pady=10)

                                # Top-up Amount
                                tk.Label(section_frame_bw, text="Top-up Amount:", bg="white", font=("Arial", 12)).grid(
                                    row=3, column=0, padx=10, pady=10, sticky="w")
                                topup_entry = tk.Entry(section_frame_bw, font=("Arial", 12))
                                topup_entry.grid(row=3, column=1, padx=10, pady=10)

                                # Payment Reference Number
                                tk.Label(section_frame_bw, text="Payment Reference No:", bg="white",
                                         font=("Arial", 12)).grid(row=4, column=0, padx=10, pady=10, sticky="w")
                                topup_ref_entry = tk.Entry(section_frame_bw, font=("Arial", 12))
                                topup_ref_entry.grid(row=4, column=1, padx=10, pady=10)

                                # Mapping for customer info
                                cust_id_to_name = {}
                                cust_id_to_currency = {}

                                def update_info(event=None):
                                    selected_id = cust_id_var.get()
                                    print(f"Selected ID: {selected_id}")  # DEBUG
                                    print(f"Name from mapping: {cust_id_to_name.get(selected_id)}")
                                    print(f"Currency from mapping: {cust_id_to_currency.get(selected_id)}")

                                    cust_name_var.set(cust_id_to_name.get(selected_id, ""))
                                    # currency_entry.config(state="normal")  # temporarily enable
                                    currency_var.set(cust_id_to_currency.get(selected_id, ""))
                                    # currency_entry.config(state="readonly")  # set back to readonly

                                    currency_entry.configure(textvariable=currency_var)

                                def fetch_customer_list():
                                    try:
                                        cursor = self.db.cursor()
                                        cursor.execute("""
                                            SELECT csd.cust_id, cd.cust_nm, csd.currency
                                            FROM customer_savings_dtl csd
                                            JOIN customer_dtl cd ON csd.cust_id = cd.cust_id
                                        """)
                                        customers = cursor.fetchall()

                                        cust_ids = [row[0] for row in customers]
                                        cust_id_dropdown['values'] = cust_ids

                                        for row in customers:
                                            cust_id, cust_name, currency = row
                                            print(f"Mapping: {cust_id} -> {cust_name}, {currency}")  # DEBUG PRINT
                                            cust_id_to_name[cust_id] = cust_name
                                            cust_id_to_currency[cust_id] = currency

                                    except mysql.connector.Error as err:
                                        messagebox.showerror("Database Error", f"Error: {err}")

                                # Call once to load customers
                                fetch_customer_list()

                                # Bind AFTER dropdown is populated
                                cust_id_dropdown.bind("<<ComboboxSelected>>", update_info)

                                def submit_topup():

                                    cust_id = cust_id_var.get()
                                    ref_no = topup_ref_entry.get()
                                    currency = currency_var.get()

                                    try:
                                        topup_amount = float(topup_entry.get())

                                    except ValueError:
                                        messagebox.showwarning("Input Error", "Top-up amount must be a number.")
                                        return

                                    if not cust_id or topup_amount <= 0 or not ref_no or not currency:
                                        messagebox.showwarning("Input Error",
                                                               "Please fill all fields with valid values.")
                                        return

                                    try:
                                        cursor = self.db.cursor()
                                        cursor.execute(
                                            "SELECT saving_id, saving_blc FROM customer_savings_dtl WHERE cust_id = %s",
                                            (cust_id,))
                                        row = cursor.fetchone()

                                        if row:

                                            saving_id, current_balance = row
                                            new_balance = float(current_balance) + topup_amount

                                            # Update balance
                                            cursor.execute("""
                                                UPDATE customer_savings_dtl 
                                                SET saving_blc = %s, date_updated = NOW() 
                                                WHERE cust_id = %s
                                            """, (new_balance, cust_id))

                                            # Generate new log_id
                                            # today_str = datetime.datetime.now().strftime("%Y%m%d")
                                            today_str = datetime.now().strftime("%Y%m%d")
                                            prefix = f"{today_str}LOG"

                                            cursor.execute("""
                                                SELECT log_id FROM customer_saving_log
                                                WHERE log_id LIKE %s
                                                ORDER BY log_id DESC LIMIT 1
                                            """, (prefix + '%',))

                                            last_log = cursor.fetchone()
                                            if last_log:
                                                last_num = int(last_log[0].replace(prefix, ""))
                                                new_log_num = last_num + 1
                                            else:
                                                new_log_num = 1

                                            new_log_id = f"{prefix}{new_log_num}"

                                            # Log transaction with log_id
                                            cursor.execute("""
                                                INSERT INTO customer_saving_log 
                                                (log_id, cust_id, saving_id, payment_amount, payment_ref_no, currency, date_updated)
                                                VALUES (%s, %s, %s, %s, %s, %s, NOW())
                                            """, (new_log_id, cust_id, saving_id, topup_amount, ref_no, currency))

                                        else:
                                            messagebox.showerror("Top-up Error",
                                                                 "Customer does not have a savings account.")
                                            return

                                        self.db.commit()
                                        messagebox.showinfo("Success", f"Balance updated for customer {cust_id}")

                                        # Reset fields
                                        topup_entry.delete(0, tk.END)
                                        topup_ref_entry.delete(0, tk.END)
                                        cust_id_var.set("")
                                        cust_name_var.set("")
                                        currency_var.set("")
                                        load_balance_data()

                                    except mysql.connector.Error as err:
                                        messagebox.showerror("Database Error", f"Error: {err}")

                                # Submit & Refresh Buttons

                                button_frame = tk.Frame(section_frame_bw, bg="white")
                                button_frame.grid(row=5, column=0, columnspan=2, pady=20)
                                tk.Button(button_frame, text="Submit Top-up", command=submit_topup, bg="#4CAF50",
                                          fg="white", font=("Arial", 12)).pack(side="left", padx=10)
                                tk.Button(button_frame, text="⟳ Refresh", command=fetch_customer_list, bg="#2196F3",
                                          fg="white", font=("Arial", 12)).pack(side="left", padx=10)


                            elif section_title_bw == "Add New Account Balance":

                                # Labels & inputs
                                tk.Label(section_frame_bw, text="Customer ID:", bg="white", font=("Arial", 12)).grid(
                                    row=0, column=0, padx=10, pady=5, sticky="w")
                                new_cust_id_var = tk.StringVar()
                                new_cust_id_dropdown = ttk.Combobox(section_frame_bw, textvariable=new_cust_id_var,
                                                                    font=("Arial", 12), state="readonly")
                                new_cust_id_dropdown.grid(row=0, column=1, padx=10, pady=5)

                                tk.Label(section_frame_bw, text="Customer Name:", bg="white", font=("Arial", 12)).grid(
                                    row=1, column=0, padx=10, pady=5, sticky="w")
                                new_cust_name_var = tk.StringVar()
                                new_cust_name_entry = tk.Entry(section_frame_bw, textvariable=new_cust_name_var,
                                                               font=("Arial", 12), state="readonly")
                                new_cust_name_entry.grid(row=1, column=1, padx=10, pady=5)

                                tk.Label(section_frame_bw, text="Currency:", bg="white", font=("Arial", 12)).grid(row=2,
                                                                                                                  column=0,
                                                                                                                  padx=10,
                                                                                                                  pady=5,
                                                                                                                  sticky="w")
                                currency_var = tk.StringVar()
                                currency_dropdown = ttk.Combobox(section_frame_bw, textvariable=currency_var,
                                                                 font=("Arial", 12), state="readonly")
                                currency_dropdown['values'] = ("IDR", "MYR", "USD", "SGD")
                                currency_dropdown.grid(row=2, column=1, padx=10, pady=5)

                                tk.Label(section_frame_bw, text="Balance Amount:", bg="white", font=("Arial", 12)).grid(
                                    row=3, column=0, padx=10, pady=5, sticky="w")
                                balance_amount_entry = tk.Entry(section_frame_bw, font=("Arial", 12))
                                balance_amount_entry.grid(row=3, column=1, padx=10, pady=5)

                                tk.Label(section_frame_bw, text="Payment Reference No:", bg="white",
                                         font=("Arial", 12)).grid(row=4, column=0, padx=10, pady=5, sticky="w")
                                ref_no_entry = tk.Entry(section_frame_bw, font=("Arial", 12))
                                ref_no_entry.grid(row=4, column=1, padx=10, pady=5)

                                def fetch_customers_for_new_account():
                                    try:
                                        cursor = self.db.cursor()
                                        cursor.execute("SELECT cust_id, cust_nm FROM customer_dtl")
                                        customers = cursor.fetchall()
                                        new_cust_id_dropdown['values'] = [row[0] for row in customers]
                                        id_to_name = {row[0]: row[1] for row in customers}

                                        def update_name(event):
                                            selected = new_cust_id_var.get()
                                            new_cust_name_var.set(id_to_name.get(selected, ""))

                                        new_cust_id_dropdown.bind("<<ComboboxSelected>>", update_name)

                                    except mysql.connector.Error as err:
                                        messagebox.showerror("Database Error", f"Error: {err}")

                                fetch_customers_for_new_account()

                                def generate_saving_id():
                                    try:
                                        cursor = self.db.cursor()
                                        cursor.execute("SELECT COUNT(*) FROM customer_savings_dtl")
                                        count = cursor.fetchone()[0]
                                        return f"SV{count + 1}"
                                    except:
                                        return "SV1"

                                def submit_new_account_balance():
                                    cust_id = new_cust_id_var.get()
                                    cust_name = new_cust_name_var.get()
                                    currency = currency_var.get()

                                    try:
                                        balance = float(balance_amount_entry.get())
                                    except ValueError:
                                        messagebox.showwarning("Input Error", "Balance must be a valid number.")
                                        return

                                    ref_no = ref_no_entry.get()
                                    saving_id = generate_saving_id()

                                    if not all([cust_id, cust_name, currency, ref_no]) or balance <= 0:
                                        messagebox.showwarning("Input Error",
                                                               "All fields are required and amount must be > 0.")
                                        return

                                    try:
                                        cursor = self.db.cursor()

                                        # Insert into customer_savings_dtl
                                        cursor.execute("""
                                            INSERT INTO customer_savings_dtl (cust_id, cust_nm, saving_id, saving_blc, currency, date_updated)
                                            VALUES (%s, %s, %s, %s, %s, NOW())
                                        """, (cust_id, cust_name, saving_id, balance, currency))

                                        # Generate custom log_id
                                        today_str = datetime.now().strftime("%Y%m%d")
                                        prefix = f"{today_str}LOG"

                                        cursor.execute("""
                                            SELECT log_id FROM customer_saving_log
                                            WHERE log_id LIKE %s
                                            ORDER BY log_id DESC LIMIT 1
                                        """, (prefix + '%',))

                                        last_log = cursor.fetchone()
                                        if last_log:
                                            last_num = int(last_log[0].replace(prefix, ""))
                                            new_log_num = last_num + 1
                                        else:
                                            new_log_num = 1

                                        new_log_id = f"{prefix}{new_log_num}"

                                        # Insert into customer_saving_log with custom log_id
                                        cursor.execute("""
                                            INSERT INTO customer_saving_log 
                                            (log_id, cust_id, saving_id, payment_amount, payment_ref_no, currency, date_updated)
                                            VALUES (%s, %s, %s, %s, %s, %s, NOW())
                                        """, (new_log_id, cust_id, saving_id, balance, ref_no, currency))

                                        self.db.commit()
                                        messagebox.showinfo("Success", f"New account added for customer {cust_id}")

                                        # Clear fields
                                        new_cust_id_var.set("")
                                        new_cust_name_var.set("")
                                        currency_var.set("")
                                        balance_amount_entry.delete(0, tk.END)
                                        ref_no_entry.delete(0, tk.END)

                                        load_balance_data()

                                    except mysql.connector.Error as err:
                                        messagebox.showerror("Database Error", f"Error: {err}")

                                tk.Button(section_frame_bw, text="Add Account Balance",
                                          command=submit_new_account_balance,
                                          bg="#2196F3", fg="white", font=("Arial", 12)).grid(row=5, column=0,
                                                                                             columnspan=2, pady=15)

                                # 🔄 Add refresh button here
                                tk.Button(section_frame_bw, text="Refresh Customer List",
                                          command=fetch_customers_for_new_account,
                                          bg="#4CAF50", fg="white", font=("Arial", 11)).grid(row=5, column=2, padx=10,
                                                                                             pady=5)


                    else:
                        # For other sections, simply add the label
                        label = tk.Label(section_frame_buyer, text=section_text, font=("Arial", 14), wraplength=800,
                                         justify="left", bg="white")
                        label.pack(padx=20, pady=20)

            elif tab_name == "Budgeting & Forecasting":
                inner_notebook_bf = ttk.Notebook(tab)
                inner_notebook_bf.pack(fill="both", expand=True)

                bf_sections = {
                    "Budgeting": "📊 Plan financials and predict future trends in funding and expenses.",
                    "Buyer Forecasting": "📊 Plan financials and predict future trends in funding and expenses.",
                }

                for section_title_bf, section_text in bf_sections.items():
                    section_frame_bf = tk.Frame(inner_notebook_bf, bg="white")
                    inner_notebook_bf.add(section_frame_bf, text=section_title_bf)

    def show_purchasing_tabs(self):
        from tkinter import ttk
        import tkinter as tk
        import mysql.connector
        from tkinter import messagebox
        import datetime
        from tkcalendar import DateEntry

        # Load items and departments from DB
        try:
            conn = mysql.connector.connect(
                host=self.db_host,
                port=int(self.db_port),
                user=self.db_user,
                password=self.db_pass,
                database=self.db_name
            )
            cursor = conn.cursor()

            # Load items
            cursor.execute("SELECT itm_id, itm_nm FROM pur_itm_dtl")
            items = cursor.fetchall()
            item_id_list = [row[0] for row in items]
            item_dict = {row[0]: row[1] for row in items}

            # Load departments
            cursor.execute("SELECT dept_name FROM dept_dtl")
            departments = [row[0] for row in cursor.fetchall()]

            # Load items and their units
            cursor.execute("SELECT itm_id, itm_nm, unit FROM pur_itm_dtl")
            items = cursor.fetchall()
            item_id_list = [row[0] for row in items]
            item_dict = {row[0]: (row[1], row[2]) for row in items}  # id: (name, unit)

            cursor.close()
            conn.close()

        except Exception as e:
            messagebox.showerror("Database Error", str(e))
            item_id_list = []
            item_dict = {}
            departments = []

        # Define inner function to handle insert
        def insert_purchase_request(data_fields):
            try:
                conn = mysql.connector.connect(
                    host=self.db_host,
                    port=int(self.db_port),
                    user=self.db_user,
                    password=self.db_pass,
                    database=self.db_name
                )
                cursor = conn.cursor()

                today_str = datetime.datetime.now().strftime('%Y%m%d')

                cursor.execute("SELECT COUNT(*) FROM pur_req WHERE pur_req_id LIKE %s", (today_str + "%",))
                count_req = cursor.fetchone()[0] + 1
                pur_req_id = f"{today_str}{count_req:04d}"

                cursor.execute("SELECT COUNT(*) FROM pur_req WHERE pur_req_apv_id LIKE %s", (today_str + "REQ%",))
                count_apv = cursor.fetchone()[0] + 1
                pur_req_apv_id = f"{today_str}REQ{count_apv:04d}"

                query = """
                    INSERT INTO pur_req (
                        pur_req_id, pur_req_apv_id,
                        pur_req_usr_name, pur_req_usr_id, pur_req_usr_role,
                        pur_req_apr_usr_id, pur_req_apr_usr_name,
                        pur_req_date, pur_req_apr_date,
                        pur_req_dept, pur_req_itm_id, pur_req_itm_name,
                        pur_req_itm_unit, pur_req_itm_qty,  -- 👈 Added this
                        date_log
                    )
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                """

                data = (
                    pur_req_id,
                    pur_req_apv_id,
                    data_fields["usr_name"],
                    data_fields["usr_id"],
                    data_fields["user_role"],
                    data_fields["apv_usr_id"],
                    data_fields["apr_usr_name"],
                    data_fields["req_date"],
                    data_fields["apr_date"],
                    data_fields["pur_req_dept"],
                    data_fields["pur_req_itm_id"],
                    data_fields["pur_req_itm_name"],
                    data_fields["pur_req_itm_unit"],
                    data_fields["pur_req_itm_qty"],  # 👈 Added this
                    datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                )

                cursor.execute(query, data)
                conn.commit()
                cursor.close()
                conn.close()

                messagebox.showinfo("Success", f"Request ID {pur_req_id} submitted successfully.")

            except Exception as e:
                messagebox.showerror("Database Error", str(e))

        # Setup UI
        style = ttk.Style()
        style.theme_use('default')
        style.configure("TNotebook.Tab", padding=[20, 10], font=("Arial", 11, "bold"),
                        background="#d0d0d0", foreground="#333", borderwidth=1)
        style.map("TNotebook.Tab",
                  background=[("selected", "#4db8ff")],
                  foreground=[("selected", "#000")])

        notebook = ttk.Notebook(self.container, style="TNotebook")
        notebook.pack(expand=True, fill='both', padx=20, pady=10)

        tabs = {
            "Purchase Requests": "📝 Create and manage internal purchase requisitions.",
            "Purchase Orders": "🛒 Generate and track official purchase orders.",
            "Delivery Tracking": "🚚 Monitor supplier deliveries and expected arrival dates.",
            "Supplier Management": "🏬 Maintain supplier profiles, contacts, and ratings.",
            "Quotation Comparison": "📊 Compare quotations from various vendors for cost-efficiency.",
            "Invoice Reconciliation": "💳 Match invoices with orders and deliveries for payment processing.",
            "Purchasing Reports": "📄 Analyze purchasing trends, costs, and supplier performance."
        }

        for tab_name, placeholder_text in tabs.items():
            tab = tk.Frame(notebook, bg="#ffffff")
            notebook.add(tab, text=tab_name)

            label = tk.Label(tab, text=placeholder_text, font=("Arial", 16), bg="#ffffff",
                             anchor="w", justify="left", wraplength=800)
            label.pack(pady=20, padx=20)

            if tab_name == "Purchase Requests":
                entries = {}
                fields = [
                    ("User Name", "usr_name"),
                    ("User ID", "usr_id"),
                    ("User Role", "user_role"),
                    ("Approval User ID", "apv_usr_id"),
                    ("Approval User Name", "apr_usr_name"),
                    ("Request Date", "req_date"),
                    ("Approval Date", "apr_date"),
                    ("Request Item Department", "pur_req_dept"),
                    ("Request Item ID", "pur_req_itm_id"),
                    ("Request Item Name", "pur_req_itm_name"),
                    ("Unit", "pur_req_itm_unit"),  # 👈 New Unit Field
                    ("Quantity", "pur_req_itm_qty")
                ]

                form_frame = tk.Frame(tab, bg="#ffffff")
                form_frame.pack(pady=10)

                for i, (label_text, field) in enumerate(fields):
                    lbl = tk.Label(form_frame, text=label_text, font=("Arial", 12), bg="#ffffff")
                    lbl.grid(row=i, column=0, padx=10, pady=5, sticky="w")
                    if field in ["req_date", "apr_date"]:
                        entry = DateEntry(form_frame, width=12, font=("Arial", 12), date_pattern='yyyy-mm-dd')
                    elif field == "pur_req_dept":
                        entry = ttk.Combobox(form_frame, values=departments, state="readonly", width=37)
                    elif field == "pur_req_itm_id":
                        entry = ttk.Combobox(form_frame, values=item_id_list, width=37)

                        def on_item_id_select(event, entry_ref=entry):
                            selected_id = entry_ref.get()
                            item_name_field = entries["pur_req_itm_name"]
                            item_unit_field = entries["pur_req_itm_unit"]

                            # Update item name
                            item_name_field.configure(state="normal")
                            item_name_field.delete(0, tk.END)
                            item_name_field.insert(0, item_dict.get(selected_id, ("", ""))[0])
                            item_name_field.configure(state="readonly")

                            # Update unit
                            item_unit_field.configure(state="normal")
                            item_unit_field.delete(0, tk.END)
                            item_unit_field.insert(0, item_dict.get(selected_id, ("", ""))[1])
                            item_unit_field.configure(state="readonly")

                        entry.bind("<<ComboboxSelected>>", on_item_id_select)

                    elif field == "pur_req_itm_name":
                        entry = tk.Entry(form_frame, width=40, state="readonly")
                    else:
                        entry = tk.Entry(form_frame, width=40)

                    entry.grid(row=i, column=1, padx=10, pady=5, sticky="w")
                    entries[field] = entry

                def submit_form():
                    data_fields = {
                        "usr_name": entries["usr_name"].get(),
                        "usr_id": entries["usr_id"].get(),
                        "user_role": entries["user_role"].get(),
                        "apv_usr_id": entries["apv_usr_id"].get(),
                        "apr_usr_name": entries["apr_usr_name"].get(),
                        "req_date": entries["req_date"].get(),
                        "apr_date": entries["apr_date"].get(),
                        "pur_req_dept": entries["pur_req_dept"].get(),
                        "pur_req_itm_id": entries["pur_req_itm_id"].get(),
                        "pur_req_itm_name": entries["pur_req_itm_name"].get(),
                        "pur_req_itm_qty": entries["pur_req_itm_qty"].get(),  # 👈 Quantity
                        "pur_req_itm_unit": entries["pur_req_itm_unit"].get()

                    }

                    insert_purchase_request(data_fields)

                submit_btn = tk.Button(tab, text="Submit Purchase Request", font=("Arial", 12, "bold"),
                                       bg="#4db8ff", fg="white", command=submit_form)
                submit_btn.pack(pady=20)

            elif tab_name == "Purchase Orders":

                def load_purchase_orders():
                    # Clear existing rows
                    for row in tree.get_children():
                        tree.delete(row)
                    try:
                        conn = mysql.connector.connect(
                            host=self.db_host,
                            port=int(self.db_port),
                            user=self.db_user,
                            password=self.db_pass,
                            database=self.db_name
                        )
                        cursor = conn.cursor()
                        cursor.execute(f"SELECT {', '.join(columns)} FROM pur_req ORDER BY pur_req_date DESC")
                        rows = cursor.fetchall()
                        for row in rows:
                            tree.insert("", "end", values=row)
                        cursor.close()
                        conn.close()
                    except Exception as e:
                        messagebox.showerror("Database Error", f"Error loading purchase orders: {str(e)}")

                # Frame to hold Treeview
                tree_frame = tk.Frame(tab, bg="#ffffff")
                tree_frame.pack(pady=10, fill="both", expand=True)

                # Scrollbars
                tree_scroll_y = tk.Scrollbar(tree_frame, orient="vertical")
                tree_scroll_y.pack(side="right", fill="y")

                tree_scroll_x = tk.Scrollbar(tree_frame, orient="horizontal")
                tree_scroll_x.pack(side="bottom", fill="x")

                refresh_btn = tk.Button(tab, text="🔄 Refresh Data", font=("Arial", 11),
                                        bg="#f0ad4e", fg="white", command=load_purchase_orders)
                refresh_btn.pack(pady=10)

                # Treeview
                columns = (
                    "pur_req_id", "pur_req_apv_id", "pur_req_usr_name", "pur_req_usr_id",
                    "pur_req_dept", "pur_req_itm_id", "pur_req_itm_name",
                    "pur_req_itm_unit", "pur_req_itm_qty", "pur_req_date", "pur_req_apr_date"
                )
                tree = ttk.Treeview(tree_frame, columns=columns, show="headings",
                                    yscrollcommand=tree_scroll_y.set, xscrollcommand=tree_scroll_x.set)

                for col in columns:
                    tree.heading(col, text=col.replace("_", " ").title())
                    tree.column(col, anchor="center", width=120)

                tree.pack(fill="both", expand=True)

                tree_scroll_y.config(command=tree.yview)
                tree_scroll_x.config(command=tree.xview)

                # Load data from pur_req

                # Initial load
                load_purchase_orders()


            elif tab_name == "Delivery Tracking":
                from tkinter import Canvas

                tracking_frame = tk.Frame(tab, bg="#ffffff")
                tracking_frame.pack(fill="both", expand=True, padx=10, pady=10)

                # Split: Left Order List and Right Canvas
                left_frame = tk.Frame(tracking_frame, bg="#ffffff", width=200)
                left_frame.pack(side="left", fill="y", padx=(0, 10))

                right_frame = tk.Frame(tracking_frame, bg="#ffffff")
                right_frame.pack(side="left", fill="both", expand=True)

                # Order Listbox
                tk.Label(left_frame, text="Order List", bg="#ffffff", font=("Arial", 12, "bold")).pack(pady=5)
                order_listbox = tk.Listbox(left_frame, font=("Arial", 11), width=20)
                order_listbox.pack(fill="y", expand=True)



                # Progress Canvas
                canvas = Canvas(right_frame, bg="white")
                canvas.pack(fill="both", expand=True)

                # Load Checkpoints from DB
                checkpoints = []
                try:
                    conn = mysql.connector.connect(
                        host=self.db_host,
                        port=int(self.db_port),
                        user=self.db_user,
                        password=self.db_pass,
                        database=self.db_name
                    )
                    cursor = conn.cursor()
                    cursor.execute("SELECT cpts_nm FROM order_cpts_dtl ORDER BY cpts_id ASC LIMIT 4")
                    checkpoints = [row[0] for row in cursor.fetchall()]
                    cursor.close()
                    conn.close()
                except Exception as e:
                    messagebox.showerror("Database Error", f"Error loading checkpoints: {str(e)}")

                # Function to draw progress bar
                def draw_progress(selected_order_id):
                    canvas.delete("all")
                    width = canvas.winfo_width()
                    height = canvas.winfo_height()
                    cx = width // 5
                    cy = height // 2
                    radius = 20
                    spacing = (width - 2 * cx) // (len(checkpoints) - 1)

                    completed = set()
                    item_nm, cus_nm = "", ""

                    try:
                        conn = mysql.connector.connect(
                            host=self.db_host,
                            port=int(self.db_port),
                            user=self.db_user,
                            password=self.db_pass,
                            database=self.db_name
                        )
                        cursor = conn.cursor()

                        # ✅ Get item and customer info
                        cursor.execute(
                            "SELECT order_item_nm, order_cus_nm FROM order_tracking_cpts WHERE order_id = %s LIMIT 1",
                            (selected_order_id,))
                        result = cursor.fetchone()
                        if result:
                            item_nm, cus_nm = result

                        # ✅ Get completed checkpoints
                        cursor.execute("SELECT cpts_nm FROM order_tracking_cpts WHERE order_id = %s",
                                       (selected_order_id,))
                        completed = {row[0] for row in cursor.fetchall()}

                        cursor.close()
                        conn.close()

                    except Exception as e:
                        messagebox.showerror("Database Error", f"Error loading tracking data: {str(e)}")
                        return

                    # 🔵 Draw checkpoint nodes
                    positions = []
                    for i, cp in enumerate(checkpoints):
                        x = cx + i * spacing
                        y = cy
                        fill_color = "green" if cp in completed else "gray"
                        canvas.create_oval(x - radius, y - radius, x + radius, y + radius, fill=fill_color, outline="")
                        canvas.create_text(x, y + 35, text=cp, font=("Arial", 10), fill="black")
                        positions.append((x, y))

                    # 🔗 Draw connecting lines
                    for i in range(len(positions) - 1):
                        color = "green" if checkpoints[i] in completed and checkpoints[i + 1] in completed else "gray"
                        canvas.create_line(positions[i][0] + radius, positions[i][1],
                                           positions[i + 1][0] - radius, positions[i + 1][1],
                                           fill=color, width=4)

                    # 📦 Display order info below progress
                    if item_nm or cus_nm:
                        info_text = f"Item: {item_nm}\nCustomer: {cus_nm}"
                        canvas.create_text(width // 2, cy + 80, text=info_text, font=("Arial", 11, "italic"),
                                           fill="black", justify="center")

                # Function to load order list
                def load_orders():
                    try:
                        conn = mysql.connector.connect(
                            host=self.db_host,
                            port=int(self.db_port),
                            user=self.db_user,
                            password=self.db_pass,
                            database=self.db_name
                        )
                        cursor = conn.cursor()
                        cursor.execute("SELECT DISTINCT order_id FROM order_tracking_cpts ORDER BY order_id DESC")
                        order_listbox.delete(0, tk.END)
                        for row in cursor.fetchall():
                            order_listbox.insert(tk.END, row[0])
                        cursor.close()
                        conn.close()
                    except Exception as e:
                        messagebox.showerror("Database Error", f"Error loading order list: {str(e)}")

                # On order selection
                def on_order_select(event):
                    selected = order_listbox.curselection()
                    if selected:
                        order_id = order_listbox.get(selected[0])
                        draw_progress(order_id)

                order_listbox.bind("<<ListboxSelect>>", on_order_select)

                # Ensure canvas redraws on resize
                canvas.bind("<Configure>", lambda e: on_order_select(None))

                # Refresh Button
                refresh_btn = tk.Button(left_frame, text="🔄 Refresh", bg="#007bff", fg="white", font=("Arial", 10),
                                        command=load_orders)
                refresh_btn.pack(pady=10)

                load_orders()


    def show_production_tabs(self):
        import tkinter as tk
        from tkinter import ttk, messagebox
        from tkcalendar import DateEntry
        import mysql.connector
        from datetime import datetime, timedelta

        # Apply shared tab style
        style = ttk.Style()
        style.theme_use('default')
        style.configure("TNotebook.Tab",
                        padding=[20, 10],
                        font=("Arial", 11, "bold"),
                        background="#d0d0d0",
                        foreground="#333",
                        borderwidth=1)
        style.map("TNotebook.Tab",
                  background=[("selected", "#4db8ff")],
                  foreground=[("selected", "#000")])

        notebook = ttk.Notebook(self.container, style="TNotebook")
        notebook.pack(expand=True, fill='both', padx=20, pady=10, ipady=100)

        tabs = {
            "Purchasing Order Form": "Create and manage production-related purchase orders.",
            "Insert Data": "Inserting New Material, Insert Stock, etc into the Material List",
            "Material Stock": "View and manage current material stock levels.",
            "Maintenance Request": "Submit and track equipment maintenance requests.",
            "Production Schedule": "Plan and monitor production schedules.",
            "Product Detail": "Manage detailed information about products.",
            "Production Flow Management": "Oversee and optimize production workflows.",
            "Machinery List": "Maintain a list of machinery and equipment.",
            "Material List": "View and manage current material.",
            "Goods Monitoring": "Track the movement and status of goods."
        }

        for tab_name, description in tabs.items():
            tab_frame = tk.Frame(notebook, bg="#ffffff")
            notebook.add(tab_frame, text=tab_name)

            if tab_name == "Purchasing Order Form":
                # Database connection
                try:
                    conn = mysql.connector.connect(
                        host=self.db_host,
                        port=self.db_port,
                        user=self.db_user,
                        password=self.db_pass,
                        database=self.db_name
                    )
                    cursor = conn.cursor()
                    cursor.execute("SELECT mat_id, mat_nm, mat_unit FROM material_dtl")
                    materials = cursor.fetchall()
                    conn.close()
                except mysql.connector.Error as err:
                    messagebox.showerror("Database Error", f"Error: {err}")
                    materials = []

                # Extract material options
                mat_names = [row[1] for row in materials]
                mat_id_map = {row[1]: row[0] for row in materials}
                mat_unit_map = {row[1]: row[2] for row in materials}

                def submit_order():
                    selected_mat_nm = material_name_var.get()
                    mat_id = mat_id_map.get(selected_mat_nm)
                    mat_unit = mat_unit_map.get(selected_mat_nm)
                    amount = amount_var.get()
                    order_date = order_date_picker.get_date()
                    order_deadline = deadline_date_picker.get_date()
                    notes = notes_entry.get("1.0", tk.END).strip()

                    if not selected_mat_nm or not amount:
                        messagebox.showwarning("Missing Data", "Please complete all required fields.")
                        return

                    try:
                        conn = mysql.connector.connect(
                            host=self.db_host,
                            port=self.db_port,
                            user=self.db_user,
                            password=self.db_pass,
                            database=self.db_name
                        )
                        cursor = conn.cursor()
                        cursor.execute("""
                            INSERT INTO material_order_dtl (mat_nm, mat_id, amount, mat_unit, order_date, order_deadline, usage_notes)
                            VALUES (%s, %s, %s, %s, %s, %s, %s)
                        """, (
                            selected_mat_nm, mat_id, amount, mat_unit, order_date, order_deadline, notes
                        ))
                        conn.commit()
                        conn.close()
                        messagebox.showinfo("Success", "Material order submitted successfully.")
                    except mysql.connector.Error as err:
                        messagebox.showerror("Database Error", f"Error: {err}")

                # Form Labels & Inputs
                label_font = ("Arial", 12)
                row = 0

                tk.Label(tab_frame, text="Material Name:", font=label_font, bg="#ffffff").grid(row=row, column=0,padx=10, pady=5,sticky="e")
                material_name_var = tk.StringVar()
                material_name_cb = ttk.Combobox(tab_frame, textvariable=material_name_var, values=mat_names,
                                                state="readonly")
                material_name_cb.grid(row=row, column=1, padx=10, pady=5, sticky="w")

                row += 1
                tk.Label(tab_frame, text="Material ID:", font=label_font, bg="#ffffff").grid(row=row, column=0, padx=10,pady=5, sticky="e")
                material_id_label = tk.Label(tab_frame, text="", font=label_font, bg="#ffffff")
                material_id_label.grid(row=row, column=1, padx=10, pady=5, sticky="w")

                def update_id_and_unit(event):
                    selected = material_name_var.get()
                    material_id_label.config(text=mat_id_map.get(selected, ""))
                    unit_label.config(text=mat_unit_map.get(selected, ""))

                material_name_cb.bind("<<ComboboxSelected>>", update_id_and_unit)

                row += 1
                tk.Label(tab_frame, text="Amount:", font=label_font, bg="#ffffff").grid(row=row, column=0, padx=10,pady=5, sticky="e")
                amount_var = tk.StringVar()
                amount_entry = ttk.Entry(tab_frame, textvariable=amount_var)
                amount_entry.grid(row=row, column=1, padx=10, pady=5, sticky="w")

                row += 1
                tk.Label(tab_frame, text="Unit:", font=label_font, bg="#ffffff").grid(row=row, column=0, padx=10,pady=5, sticky="e")
                unit_label = tk.Label(tab_frame, text="", font=label_font, bg="#ffffff")
                unit_label.grid(row=row, column=1, padx=10, pady=5, sticky="w")

                row += 1
                tk.Label(tab_frame, text="Order Date:", font=label_font, bg="#ffffff").grid(row=row, column=0, padx=10,pady=5, sticky="e")
                order_date_picker = DateEntry(tab_frame, width=18, background='darkblue', foreground='white',date_pattern='yyyy-mm-dd')
                order_date_picker.grid(row=row, column=1, padx=10, pady=5, sticky="w")

                row += 1
                tk.Label(tab_frame, text="Order Deadline:", font=label_font, bg="#ffffff").grid(row=row, column=0,padx=10, pady=5,sticky="e")
                deadline_date_picker = DateEntry(tab_frame, width=18, background='darkblue', foreground='white',date_pattern='yyyy-mm-dd')
                deadline_date_picker.grid(row=row, column=1, padx=10, pady=5, sticky="w")

                row += 1
                tk.Label(tab_frame, text="Notes:", font=label_font, bg="#ffffff").grid(row=row, column=0, padx=10,pady=5, sticky="ne")
                notes_entry = tk.Text(tab_frame, height=4, width=40)
                notes_entry.grid(row=row, column=1, padx=10, pady=5, sticky="w")

                row += 1
                submit_btn = ttk.Button(tab_frame, text="Submit Order", command=submit_order)
                submit_btn.grid(row=row, column=1, pady=15, sticky="w")

            elif tab_name == "Insert Data":
                label_font = ("Arial", 12)

                # Create Notebook for nested tabs inside "Insert Data"

                nested_tab_control = ttk.Notebook(tab_frame)
                nested_tab_control.pack(fill="both", expand=True, padx=10, pady=10)

                # --------------------- MATERIAL REGISTRATION TAB ---------------------
                material_reg_tab = tk.Frame(nested_tab_control, bg="#ffffff")
                nested_tab_control.add(material_reg_tab, text="Material Registration")

                def load_next_material_form():
                    """Generate the next material ID and reset all fields."""
                    nonlocal mat_id_label, mat_name_var, mat_type_var, mat_desc_entry, mat_unit_var

                    try:
                        conn = mysql.connector.connect(
                            host=self.db_host,
                            port=self.db_port,
                            user=self.db_user,
                            password=self.db_pass,
                            database=self.db_name
                        )
                        cursor = conn.cursor()
                        cursor.execute("SELECT MAX(CAST(SUBSTRING(mat_id, 4) AS UNSIGNED)) FROM material_dtl")
                        last_id = cursor.fetchone()[0]
                        next_id = f"MAT{(last_id + 1) if last_id else 1}"
                        conn.close()
                    except mysql.connector.Error as err:
                        messagebox.showerror("Database Error", f"Error: {err}")
                        next_id = "MAT1"

                    mat_id_label.config(text=next_id)
                    mat_name_var.set("")
                    mat_type_var.set("")
                    mat_desc_entry.delete("1.0", tk.END)
                    mat_unit_var.set("")

                # --- Form variables
                mat_name_var = tk.StringVar()
                mat_type_var = tk.StringVar()
                mat_desc_var = tk.StringVar()
                mat_unit_var = tk.StringVar()

                # --- Layout
                row = 0
                tk.Label(material_reg_tab, text="Material ID:", font=label_font, bg="#ffffff").grid(row=row, column=0,padx=10, pady=5,sticky="e")
                mat_id_label = tk.Label(material_reg_tab, text="", font=label_font, bg="#ffffff")
                mat_id_label.grid(row=row, column=1, padx=10, pady=5, sticky="w")
                row += 1

                tk.Label(material_reg_tab, text="Material Name:", font=label_font, bg="#ffffff").grid(row=row, column=0,padx=10, pady=5,sticky="e")
                mat_name_entry = ttk.Entry(material_reg_tab, textvariable=mat_name_var)
                mat_name_entry.grid(row=row, column=1, padx=10, pady=5, sticky="w")
                row += 1

                tk.Label(material_reg_tab, text="Material Type:", font=label_font, bg="#ffffff").grid(row=row, column=0,padx=10, pady=5,sticky="e")
                mat_type_cb = ttk.Combobox(
                    material_reg_tab,
                    textvariable=mat_type_var,
                    values=["Finished (FERT)", "Semi-finished (HALB)", "Raw (ROH)", "Spare parts (ERSA)",
                            "Production Resourse/tool (FHMI)"],
                    state="readonly"
                )
                mat_type_cb.grid(row=row, column=1, padx=10, pady=5, sticky="w")
                row += 1

                tk.Label(material_reg_tab, text="Material Description:", font=label_font, bg="#ffffff").grid(row=row,column=0,padx=10,pady=5,sticky="ne")
                mat_desc_entry = tk.Text(material_reg_tab, height=3, width=40)
                mat_desc_entry.grid(row=row, column=1, padx=10, pady=5, sticky="w")
                row += 1

                tk.Label(material_reg_tab, text="Material Unit:", font=label_font, bg="#ffffff").grid(row=row, column=0,padx=10, pady=5,sticky="e")
                mat_unit_cb = ttk.Combobox(
                    material_reg_tab,
                    textvariable=mat_unit_var,
                    values=["kg", "lb", "ton", "m3", "ft3", "m2", "ft2", "m", "ft"],
                    state="readonly"
                )
                mat_unit_cb.grid(row=row, column=1, padx=10, pady=5, sticky="w")
                row += 1

                def submit_material():
                    mat_id = mat_id_label.cget("text")
                    mat_name = mat_name_var.get()
                    mat_type = mat_type_var.get()
                    mat_desc = mat_desc_entry.get("1.0", tk.END).strip()
                    mat_unit = mat_unit_var.get()

                    if not (mat_name and mat_type and mat_desc and mat_unit):
                        messagebox.showwarning("Validation Error", "Please fill in all fields.")
                        return

                    try:
                        conn = mysql.connector.connect(
                            host=self.db_host,
                            port=self.db_port,
                            user=self.db_user,
                            password=self.db_pass,
                            database=self.db_name
                        )
                        cursor = conn.cursor()
                        cursor.execute("""
                            INSERT INTO material_dtl (mat_id, mat_nm, mat_type, mat_desc, mat_unit)
                            VALUES (%s, %s, %s, %s, %s)
                        """, (mat_id, mat_name, mat_type, mat_desc, mat_unit))
                        conn.commit()
                        conn.close()

                        messagebox.showinfo("Success", f"Material {mat_id} registered successfully.")
                        load_next_material_form()

                    except mysql.connector.Error as err:
                        messagebox.showerror("Database Error", f"Error: {err}")

                submit_btn = tk.Button(material_reg_tab, text="➕ Submit Material", bg="#4CAF50", fg="white",font=("Arial", 10, "bold"), padx=10, pady=5,command=submit_material)
                submit_btn.grid(row=row, column=1, padx=10, pady=15, sticky="w")

                # Initial form load
                load_next_material_form()

                # --------------------- ADD STOCK TAB ---------------------
                add_stock_tab = tk.Frame(nested_tab_control, bg="#ffffff")
                nested_tab_control.add(add_stock_tab, text="Add Stock")
                stock_row = 0
                stock_mat_name_var = tk.StringVar()
                stock_mat_amount_var = tk.StringVar()
                stock_mat_id_var = tk.StringVar()
                stock_mat_unit_var = tk.StringVar()

                def update_selected_material(e=None):
                    selected = stock_mat_name_var.get()
                    try:
                        conn = mysql.connector.connect(
                            host=self.db_host,
                            port=self.db_port,
                            user=self.db_user,
                            password=self.db_pass,
                            database=self.db_name
                        )

                        cursor = conn.cursor()
                        cursor.execute("SELECT mat_id, mat_unit FROM material_dtl WHERE mat_nm = %s", (selected,))
                        result = cursor.fetchone()

                        if result:
                            stock_mat_id_var.set(result[0])
                            stock_mat_unit_var.set(result[1])
                        conn.close()

                    except mysql.connector.Error as err:
                        messagebox.showerror("Database Error", f"Error: {err}")
                # Get materials

                try:
                    conn = mysql.connector.connect(
                        host=self.db_host,
                        port=self.db_port,
                        user=self.db_user,
                        password=self.db_pass,
                        database=self.db_name
                    )
                    cursor = conn.cursor()
                    cursor.execute("SELECT mat_nm FROM material_dtl")
                    material_names = [row[0] for row in cursor.fetchall()]
                    conn.close()

                except mysql.connector.Error as err:
                    messagebox.showerror("Database Error", f"Error: {err}")
                    material_names = []

                tk.Label(add_stock_tab, text="Material Name:", font=label_font, bg="#ffffff").grid(row=stock_row,column=0, padx=10,pady=5, sticky="e")
                mat_cb = ttk.Combobox(add_stock_tab, textvariable=stock_mat_name_var, values=material_names,state="readonly")
                mat_cb.grid(row=stock_row, column=1, padx=10, pady=5, sticky="w")
                mat_cb.bind("<<ComboboxSelected>>", update_selected_material)
                stock_row += 1
                tk.Label(add_stock_tab, text="Material ID:", font=label_font, bg="#ffffff").grid(row=stock_row,column=0, padx=10,pady=5, sticky="e")
                tk.Label(add_stock_tab, textvariable=stock_mat_id_var, font=label_font, bg="#ffffff").grid(row=stock_row, column=1, padx=10, pady=5, sticky="w")
                stock_row += 1
                tk.Label(add_stock_tab, text="Material Unit:", font=label_font, bg="#ffffff").grid(row=stock_row,column=0, padx=10,pady=5, sticky="e")
                tk.Label(add_stock_tab, textvariable=stock_mat_unit_var, font=label_font, bg="#ffffff").grid(row=stock_row, column=1, padx=10, pady=5, sticky="w")
                stock_row += 1
                tk.Label(add_stock_tab, text="Material Amount:", font=label_font, bg="#ffffff").grid(row=stock_row,column=0, padx=10,pady=5, sticky="e")
                amount_entry = ttk.Entry(add_stock_tab, textvariable=stock_mat_amount_var)
                amount_entry.grid(row=stock_row, column=1, padx=10, pady=5, sticky="w")
                stock_row += 1

                def insert_stock():
                    mat_nm = stock_mat_name_var.get()
                    mat_id = stock_mat_id_var.get()
                    mat_unit = stock_mat_unit_var.get()
                    amount = stock_mat_amount_var.get()

                    if not all([mat_nm, mat_id, mat_unit, amount]):
                        messagebox.showwarning("Incomplete Form", "Please complete all fields.")
                        return

                    try:
                        amount = float(amount)
                    except ValueError:
                        messagebox.showerror("Input Error", "Material amount must be a number.")
                        return

                    try:
                        conn = mysql.connector.connect(
                            host=self.db_host,
                            port=self.db_port,
                            user=self.db_user,
                            password=self.db_pass,
                            database=self.db_name
                        )
                        cursor = conn.cursor()

                        # Check if material already exists
                        cursor.execute("SELECT mat_amount FROM material_stock_dtl WHERE mat_id = %s", (mat_id,))
                        existing = cursor.fetchone()

                        if existing:
                            # Update the amount
                            current_amount = float(existing[0])  # Convert to float
                            new_total = current_amount + amount

                            cursor.execute("""
                                UPDATE material_stock_dtl
                                SET mat_amount = %s, date_updated = NOW()
                                WHERE mat_id = %s
                            """, (new_total, mat_id))

                            conn.commit()
                            messagebox.showinfo("Success", f"Stock updated: {current_amount} + {amount} = {new_total}")

                        else:
                            # Generate a new stock ID
                            cursor.execute(
                                "SELECT MAX(CAST(SUBSTRING(mat_stock_id, 3) AS UNSIGNED)) FROM material_stock_dtl")
                            last_stock_id = cursor.fetchone()[0]
                            next_stock_id = f"ST{(last_stock_id + 1) if last_stock_id else 1}"

                            cursor.execute("""
                                INSERT INTO material_stock_dtl (mat_stock_id, mat_id, mat_nm, mat_unit, mat_amount, date_updated)
                                VALUES (%s, %s, %s, %s, %s, NOW())
                            """, (next_stock_id, mat_id, mat_nm, mat_unit, amount))

                            conn.commit()
                            messagebox.showinfo("Success", "Stock inserted successfully.")

                        conn.close()

                        # Reset form
                        stock_mat_name_var.set("")
                        stock_mat_id_var.set("")
                        stock_mat_unit_var.set("")
                        stock_mat_amount_var.set("")
                        mat_cb.set("")  # Reset combobox selection

                    except mysql.connector.Error as err:
                        messagebox.showerror("Database Error", f"Error: {err}")

                insert_stock_btn = tk.Button(add_stock_tab, text="➕ Insert Stock", bg="#4CAF50", fg="white",font=("Arial", 10, "bold"), padx=10, pady=5, command=insert_stock)
                insert_stock_btn.grid(row=stock_row, column=1, padx=10, pady=15, sticky="w")

                def refresh_material_names():
                    try:
                        conn = mysql.connector.connect(
                            host=self.db_host,
                            port=self.db_port,
                            user=self.db_user,
                            password=self.db_pass,
                            database=self.db_name
                        )
                        cursor = conn.cursor()
                        cursor.execute("SELECT mat_nm FROM material_dtl")
                        material_names = [row[0] for row in cursor.fetchall()]
                        conn.close()

                        mat_cb['values'] = material_names  # Update the combobox values

                    except mysql.connector.Error as err:
                        messagebox.showerror("Database Error", f"Error: {err}")

                def on_tab_changed(event):
                    selected_tab = event.widget.tab(event.widget.index("current"))["text"]
                    if selected_tab == "Add Stock":
                        refresh_material_names()

                nested_tab_control.bind("<<NotebookTabChanged>>", on_tab_changed)

                # --------------------- SPARE PART REGISTRATION TAB ---------------------
                spare_part_tab = tk.Frame(nested_tab_control, bg="#ffffff")
                nested_tab_control.add(spare_part_tab, text="Spare Part Registration")

                part_name_var = tk.StringVar()
                part_type_var = tk.StringVar()
                part_unit_var = tk.StringVar()

                # Generate next Part ID
                def load_next_part_form():
                    nonlocal part_id_label
                    try:
                        conn = mysql.connector.connect(
                            host=self.db_host,
                            port=self.db_port,
                            user=self.db_user,
                            password=self.db_pass,
                            database=self.db_name
                        )
                        cursor = conn.cursor()
                        cursor.execute("SELECT MAX(CAST(SUBSTRING(part_id, 5) AS UNSIGNED)) FROM maintenance_part_list")
                        last_id = cursor.fetchone()[0]
                        next_id = f"PAID{(last_id + 1) if last_id else 1}"
                        conn.close()
                    except mysql.connector.Error as err:
                        messagebox.showerror("Database Error", f"Error: {err}")
                        next_id = "PAID1"

                    part_id_label.config(text=next_id)
                    part_name_var.set("")
                    part_type_var.set("")
                    part_desc_entry.delete("1.0", tk.END)
                    part_unit_var.set("")

                # Layout
                part_row = 0
                tk.Label(spare_part_tab, text="Part ID:", font=label_font, bg="#ffffff").grid(row=part_row, column=0,padx=10, pady=5,sticky="e")
                part_id_label = tk.Label(spare_part_tab, text="", font=label_font, bg="#ffffff")
                part_id_label.grid(row=part_row, column=1, padx=10, pady=5, sticky="w")
                part_row += 1

                tk.Label(spare_part_tab, text="Part Name:", font=label_font, bg="#ffffff").grid(row=part_row, column=0,padx=10, pady=5,sticky="e")
                part_name_entry = ttk.Entry(spare_part_tab, textvariable=part_name_var)
                part_name_entry.grid(row=part_row, column=1, padx=10, pady=5, sticky="w")
                part_row += 1

                tk.Label(spare_part_tab, text="Part Type:", font=label_font, bg="#ffffff").grid(row=part_row, column=0,padx=10, pady=5,sticky="e")
                part_type_cb = ttk.Combobox(
                    spare_part_tab,
                    textvariable=part_type_var,
                    values=["Standard", "Critical", "Rotables", "Consumables", "OEM", "Aftermarket"],
                    state="readonly"
                )
                part_type_cb.grid(row=part_row, column=1, padx=10, pady=5, sticky="w")
                part_row += 1

                tk.Label(spare_part_tab, text="Part Description:", font=label_font, bg="#ffffff").grid(row=part_row,column=0,padx=10, pady=5,sticky="ne")
                part_desc_entry = tk.Text(spare_part_tab, height=3, width=40)
                part_desc_entry.grid(row=part_row, column=1, padx=10, pady=5, sticky="w")
                part_row += 1

                tk.Label(spare_part_tab, text="Part Unit:", font=label_font, bg="#ffffff").grid(row=part_row, column=0,padx=10, pady=5,sticky="e")
                part_unit_cb = ttk.Combobox(
                    spare_part_tab,
                    textvariable=part_unit_var,
                    values=["Pcs", "Set", "Cup", "Bottle", "Liter", "Pack", "Lot"],
                    state="readonly"
                )
                part_unit_cb.grid(row=part_row, column=1, padx=10, pady=5, sticky="w")
                part_row += 1

                def submit_part():
                    part_id = part_id_label.cget("text")
                    part_name = part_name_var.get()
                    part_type = part_type_var.get()
                    part_desc = part_desc_entry.get("1.0", tk.END).strip()
                    part_unit = part_unit_var.get()
                    date_created = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

                    if not (part_name and part_type and part_desc and part_unit):
                        messagebox.showwarning("Validation Error", "Please fill in all fields.")
                        return

                    try:
                        conn = mysql.connector.connect(
                            host=self.db_host,
                            port=self.db_port,
                            user=self.db_user,
                            password=self.db_pass,
                            database=self.db_name
                        )
                        cursor = conn.cursor()
                        cursor.execute("""
                            INSERT INTO maintenance_part_list (part_id, part_nm, part_type, part_desc, part_unit, date_created)
                            VALUES (%s, %s, %s, %s, %s, %s)
                        """, (part_id, part_name, part_type, part_desc, part_unit, date_created))
                        conn.commit()
                        conn.close()

                        messagebox.showinfo("Success", f"Part {part_id} registered successfully.")
                        load_next_part_form()

                    except mysql.connector.Error as err:
                        messagebox.showerror("Database Error", f"Error: {err}")

                submit_part_btn = tk.Button(spare_part_tab, text="➕ Submit Spare Part", bg="#4CAF50", fg="white",
                                            font=("Arial", 10, "bold"), padx=10, pady=5, command=submit_part)
                submit_part_btn.grid(row=part_row, column=1, padx=10, pady=15, sticky="w")

                # Refresh Button
                refresh_btn = tk.Button(spare_part_tab, text="🔄 Refresh Form", bg="#2196F3", fg="white",
                                        font=("Arial", 10, "bold"), padx=10, pady=5, command=load_next_part_form)
                refresh_btn.grid(row=part_row + 1, column=1, padx=10, pady=5, sticky="w")

                # Initial form load
                load_next_part_form()

                # ------------------ ADD PRODUCTION SCHEDULE TAB ------------------

                production_tab = tk.Frame(nested_tab_control, bg="#ffffff")
                nested_tab_control.add(production_tab, text="Add Production Schedule")

                # Variables
                prod_name_var = tk.StringVar()
                prod_id_var = tk.StringVar()
                prod_desc_var = tk.StringVar()
                prod_level_var = tk.StringVar()
                prod_time_var = tk.StringVar()
                prod_date_var = tk.StringVar()

                # Load Product Names from DB
                def load_product_names():
                    try:
                        conn = mysql.connector.connect(
                            host=self.db_host,
                            port=self.db_port,
                            user=self.db_user,
                            password=self.db_pass,
                            database=self.db_name
                        )
                        cursor = conn.cursor()
                        cursor.execute("SELECT DISTINCT prod_nm FROM production_process_dtl")
                        names = [row[0] for row in cursor.fetchall()]
                        prod_name_cb['values'] = names
                        cursor.close()
                        conn.close()
                    except mysql.connector.Error as err:
                        messagebox.showerror("Database Error", f"Error: {err}")

                # Update ID and Desc when Product Name is selected
                def update_prod_details(event=None):
                    selected_name = prod_name_var.get()
                    if not selected_name:
                        return

                    try:
                        conn = mysql.connector.connect(
                            host=self.db_host,
                            port=self.db_port,
                            user=self.db_user,
                            password=self.db_pass,
                            database=self.db_name
                        )
                        cursor = conn.cursor()
                        cursor.execute("SELECT prod_id, prod_desc FROM production_process_dtl WHERE prod_nm = %s",
                                       (selected_name,))
                        result = cursor.fetchone()
                        if result:
                            prod_id_var.set(result[0])
                            prod_desc_var.set(result[1])
                        cursor.close()
                        conn.close()
                    except mysql.connector.Error as err:
                        messagebox.showerror("Database Error", f"Error: {err}")

                # Generate Next Schedule ID
                def load_next_schedule_id():
                    nonlocal sched_id_label
                    try:
                        conn = mysql.connector.connect(
                            host=self.db_host,
                            port=self.db_port,
                            user=self.db_user,
                            password=self.db_pass,
                            database=self.db_name
                        )
                        cursor = conn.cursor()
                        cursor.execute(
                            "SELECT MAX(CAST(SUBSTRING(sched_id, 4) AS UNSIGNED)) FROM production_schedule_dtl")
                        last_id = cursor.fetchone()[0]
                        next_id = f"SCH{(last_id + 1) if last_id else 1}"
                        conn.close()
                    except mysql.connector.Error as err:
                        messagebox.showerror("Database Error", f"Error: {err}")
                        next_id = "SCH1"

                    sched_id_label.config(text=next_id)

                    # CLEAR FORM FIELDS
                    prod_name_var.set("")
                    prod_id_var.set("")
                    prod_desc_var.set("")
                    prod_level_var.set("")

                    prod_time_var.set("") # <-- FIXED: Clear time via the StringVar
                    prod_date_entry.set_date(datetime.now())

                    # LOAD PRODUCT NAMES AGAIN
                    load_product_names()  # <- Add this line to refresh the dropdown

                # Submit Schedule
                def submit_schedule():
                    sched_id = sched_id_label.cget("text")
                    prod_nm = prod_name_var.get()
                    prod_id = prod_id_var.get()
                    prod_desc = prod_desc_var.get()
                    prod_level = prod_level_var.get()
                    prod_tm = prod_time_cb.get()
                    prod_dt = prod_date_entry.get_date().strftime("%Y-%m-%d")
                    user_nm = self.username  # from login

                    if not all([prod_nm, prod_id, prod_desc, prod_level, prod_tm, prod_dt]):
                        messagebox.showwarning("Validation Error", "Please complete all fields.")
                        return

                    try:
                        conn = mysql.connector.connect(
                            host=self.db_host,
                            port=self.db_port,
                            user=self.db_user,
                            password=self.db_pass,
                            database=self.db_name
                        )
                        cursor = conn.cursor()
                        cursor.execute("""
                            INSERT INTO production_schedule_dtl (sched_id, prod_nm, prod_id, prod_desc, prod_level, prod_tm, prod_dt, user_nm)
                            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                        """, (sched_id, prod_nm, prod_id, prod_desc, prod_level, prod_tm, prod_dt, user_nm))
                        conn.commit()
                        conn.close()
                        messagebox.showinfo("Success", f"Schedule {sched_id} added successfully.")
                        load_next_schedule_id()
                    except mysql.connector.Error as err:
                        messagebox.showerror("Database Error", f"Error: {err}")

                # UI Layout
                label_font = ("Arial", 10, "bold")
                row = 0
                tk.Label(production_tab, text="Schedule ID:", font=label_font, bg="#ffffff").grid(row=row, column=0,padx=10, pady=5,sticky="e")
                sched_id_label = tk.Label(production_tab, text="", font=label_font, bg="#ffffff")
                sched_id_label.grid(row=row, column=1, padx=10, pady=5, sticky="w")
                row += 1

                tk.Label(production_tab, text="Production Name:", font=label_font, bg="#ffffff").grid(row=row, column=0,padx=10, pady=5,sticky="e")
                prod_name_cb = ttk.Combobox(production_tab, textvariable=prod_name_var, state="readonly")
                prod_name_cb.grid(row=row, column=1, padx=10, pady=5, sticky="w")
                prod_name_cb.bind("<<ComboboxSelected>>", update_prod_details)
                row += 1

                tk.Label(production_tab, text="Production ID:", font=label_font, bg="#ffffff").grid(row=row, column=0,padx=10, pady=5,sticky="e")
                prod_id_cb = ttk.Combobox(production_tab, textvariable=prod_id_var, state="readonly")
                prod_id_cb.grid(row=row, column=1, padx=10, pady=5, sticky="w")
                row += 1

                tk.Label(production_tab, text="Production Description:", font=label_font, bg="#ffffff").grid(row=row,column=0,padx=10,pady=5,sticky="e")
                prod_desc_cb = ttk.Combobox(production_tab, textvariable=prod_desc_var, state="readonly")
                prod_desc_cb.grid(row=row, column=1, padx=10, pady=5, sticky="w")
                row += 1

                tk.Label(production_tab, text="Production Level:", font=label_font, bg="#ffffff").grid(row=row,column=0,padx=10, pady=5,sticky="e")
                prod_level_cb = ttk.Combobox(production_tab, textvariable=prod_level_var, values=["urgent", "normal"],
                                             state="readonly")
                prod_level_cb.grid(row=row, column=1, padx=10, pady=5, sticky="w")
                row += 1

                # Function to generate time options in HH:MM (15-minute intervals)
                def generate_time_options(interval_minutes=5):
                    start_time = datetime.strptime("00:00", "%H:%M")
                    end_time = datetime.strptime("23:59", "%H:%M")
                    times = []

                    while start_time <= end_time:
                        times.append(start_time.strftime("%H:%M"))
                        start_time += timedelta(minutes=interval_minutes)

                    return times

                # Replace Entry with a Combobox time picker
                tk.Label(production_tab, text="Production Time (HH:MM):", font=label_font, bg="#ffffff").grid(row=row,column=0,padx=10,pady=5,sticky="e")
                time_options = generate_time_options()
                prod_time_cb = ttk.Combobox(production_tab, textvariable=prod_time_var, values=time_options,state="readonly")
                prod_time_cb.grid(row=row, column=1, padx=10, pady=5, sticky="w")
                row += 1

                tk.Label(production_tab, text="Production Date:", font=label_font, bg="#ffffff").grid(row=row, column=0,padx=10, pady=5,sticky="e")
                from tkcalendar import DateEntry
                prod_date_entry = DateEntry(production_tab, width=18, background='darkblue', foreground='white',
                                            borderwidth=2)
                prod_date_entry.grid(row=row, column=1, padx=10, pady=5, sticky="w")
                row += 1

                # Submit Button
                submit_btn_aps = tk.Button(production_tab, text="➕ Submit Schedule", bg="#4CAF50", fg="white",font=("Arial", 10, "bold"),padx=10, pady=5, command=submit_schedule)
                submit_btn_aps.grid(row=row, column=1, padx=10, pady=15, sticky="w")

                # Refresh Button
                refresh_btn_aps = tk.Button(production_tab, text="🔄 Refresh Form", bg="#2196F3", fg="white",font=("Arial", 10, "bold"),padx=10, pady=5, command=load_next_schedule_id)
                refresh_btn_aps.grid(row=row + 1, column=1, padx=10, pady=5, sticky="w")

                # Load initial data
                load_product_names()
                load_next_schedule_id()

                # --------------------- ADD PRODUCTION PROCESS TAB ---------------------
                add_process_tab = tk.Frame(nested_tab_control, bg="#ffffff")
                nested_tab_control.add(add_process_tab, text="Add Production Process")

                # Variables
                proc_nm_var = tk.StringVar()
                proc_desc_var = tk.StringVar()

                # Left side: Form
                form_frame = tk.Frame(add_process_tab, bg="#ffffff")
                form_frame.grid(row=0, column=0, sticky="nw", padx=20, pady=10)

                # Frame with fixed size
                table_frame_app = tk.Frame(add_process_tab, bg="#f5f5f5", bd=2, relief="groove", width=1000, height=400)
                table_frame_app.grid(row=0, column=1, padx=10, pady=10, sticky="ne")
                table_frame_app.grid_propagate(False)

                # Title Label
                tk.Label(table_frame_app, text="Production Process Name List", bg="#f5f5f5",
                         font=("Arial", 12, "bold")).place(x=10, y=5)

                # Treeview with fixed size
                columns = ("Production ID", "Production Name", "Production Description", "Created Date")
                proc_tree = ttk.Treeview(table_frame_app, columns=columns, show="headings", height=12)
                for col in columns:
                    proc_tree.heading(col, text=col)
                    proc_tree.column(col, width=240)
                proc_tree.place(x=10, y=40, width=980, height=340)

                # Generate next Product ID
                def load_next_process_form():
                    nonlocal proc_id_label
                    try:
                        conn = mysql.connector.connect(
                            host=self.db_host,
                            port=self.db_port,
                            user=self.db_user,
                            password=self.db_pass,
                            database=self.db_name
                        )
                        cursor = conn.cursor()
                        cursor.execute(
                            "SELECT MAX(CAST(SUBSTRING(prod_id, 5) AS UNSIGNED)) FROM production_process_dtl")
                        last_id = cursor.fetchone()[0]
                        next_id = f"PROD{(last_id + 1) if last_id else 1}"
                        conn.close()
                    except mysql.connector.Error as err:
                        messagebox.showerror("Database Error", f"Error: {err}")
                        next_id = "PROD1"

                    proc_id_label.config(text=next_id)
                    proc_nm_var.set("")
                    proc_desc_var.set("")
                    refresh_process_table()

                def refresh_process_table():
                    try:
                        conn = mysql.connector.connect(
                            host=self.db_host,
                            port=self.db_port,
                            user=self.db_user,
                            password=self.db_pass,
                            database=self.db_name
                        )
                        cursor = conn.cursor()
                        cursor.execute(
                            "SELECT prod_id, prod_nm, prod_desc, date_created FROM production_process_dtl ORDER BY date_created DESC")
                        records = cursor.fetchall()
                        conn.close()

                        for row in proc_tree.get_children():
                            proc_tree.delete(row)
                        for rec in records:
                            proc_tree.insert("", "end", values=rec)

                    except mysql.connector.Error as err:
                        messagebox.showerror("Database Error", f"Error loading process list:\n{err}")

                # Layout
                row = 0
                tk.Label(form_frame, text="Production ID:", font=label_font, bg="#ffffff").grid(row=row, column=0, padx=10,pady=5, sticky="e")
                proc_id_label = tk.Label(form_frame, text="", font=label_font, bg="#ffffff")
                proc_id_label.grid(row=row, column=1, padx=10, pady=5, sticky="w")
                row += 1

                tk.Label(form_frame, text="Production Name:", font=label_font, bg="#ffffff").grid(row=row, column=0,padx=10, pady=5,sticky="e")
                proc_nm_entry = ttk.Entry(form_frame, textvariable=proc_nm_var)
                proc_nm_entry.grid(row=row, column=1, padx=10, pady=5, sticky="w")
                row += 1

                tk.Label(form_frame, text="Production Description:", font=label_font, bg="#ffffff").grid(row=row, column=0,padx=10, pady=5,sticky="e")
                proc_desc_entry = ttk.Entry(form_frame, textvariable=proc_desc_var, width=40)
                proc_desc_entry.grid(row=row, column=1, padx=10, pady=5, sticky="w")
                row += 1

                # Submit handler
                def submit_process():
                    prod_id = proc_id_label.cget("text")
                    prod_nm = proc_nm_var.get()
                    prod_desc = proc_desc_var.get()
                    date_created = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

                    if not prod_nm or not prod_desc:
                        messagebox.showwarning("Validation Error", "Please fill in all fields.")
                        return

                    try:
                        conn = mysql.connector.connect(
                            host=self.db_host,
                            port=self.db_port,
                            user=self.db_user,
                            password=self.db_pass,
                            database=self.db_name
                        )
                        cursor = conn.cursor()
                        cursor.execute("""
                            INSERT INTO production_process_dtl (prod_id, prod_nm, prod_desc, date_created)
                            VALUES (%s, %s, %s, %s)
                        """, (prod_id, prod_nm, prod_desc, date_created))
                        conn.commit()
                        conn.close()

                        messagebox.showinfo("Success", f"Production Process {prod_id} added.")
                        load_next_process_form()

                    except mysql.connector.Error as err:
                        messagebox.showerror("Database Error", f"Error: {err}")

                # Submit Button
                submit_btn_app = tk.Button(form_frame, text="➕ Submit Production Process", bg="#4CAF50", fg="white",
                                       font=("Arial", 10, "bold"), padx=10, pady=5, command=submit_process)
                submit_btn_app.grid(row=row, column=1, padx=10, pady=15, sticky="w")

                # Refresh Button
                refresh_btn_app = tk.Button(form_frame, text="🔄 Refresh Form", bg="#2196F3", fg="white",
                                        font=("Arial", 10, "bold"), padx=10, pady=5, command=load_next_process_form)
                refresh_btn_app.grid(row=row + 1, column=1, padx=10, pady=5, sticky="w")

                # Initial load
                load_next_process_form()



            elif tab_name == "Material Stock":
                columns = ("mat_stock_id", "mat_id", "mat_nm", "mat_amount", "mat_unit", "date_created")

                # Treeview setup
                tree = ttk.Treeview(tab_frame, columns=columns, show="headings")
                tree.pack(expand=True, fill="both", padx=20, pady=(10, 0))

                # Define column headings
                tree.heading("mat_stock_id", text="Stock ID")
                tree.heading("mat_id", text="Material ID")
                tree.heading("mat_nm", text="Material Name")
                tree.heading("mat_amount", text="Stock Amount")
                tree.heading("mat_unit", text="Unit")
                tree.heading("date_created", text="Updated")

                # Configure column widths and alignment
                tree.column("mat_stock_id", anchor="center", width=100)
                tree.column("mat_id", anchor="center", width=100)
                tree.column("mat_nm", anchor="w", width=200)
                tree.column("mat_amount", anchor="center", width=120)
                tree.column("mat_unit", anchor="center", width=100)
                tree.column("date_created", anchor="center", width=150)

                def load_stock_data():
                    """Fetch and display material stock data from the database."""
                    # Clear existing data
                    for item in tree.get_children():
                        tree.delete(item)
                    try:
                        conn = mysql.connector.connect(
                            host=self.db_host,
                            port=self.db_port,
                            user=self.db_user,
                            password=self.db_pass,
                            database=self.db_name
                        )
                        cursor = conn.cursor()
                        cursor.execute(
                            "SELECT mat_stock_id, mat_id, mat_nm, mat_amount, mat_unit, date_updated FROM material_stock_dtl"
                        )
                        rows = cursor.fetchall()
                        for row in rows:
                            tree.insert("", tk.END, values=row)
                        conn.close()
                    except mysql.connector.Error as err:
                        messagebox.showerror("Database Error", f"Error: {err}")

                # Load data when the tab is created
                load_stock_data()

                # Refresh Button
                refresh_btn = tk.Button(tab_frame, text="🔄 Refresh Data", bg="#4CAF50", fg="white",
                                        font=("Arial", 10, "bold"), padx=10, pady=5,command=load_stock_data)
                refresh_btn.pack(pady=10, anchor="ne", padx=20)

            elif tab_name == "Material List":
                material_table_frame = tk.Frame(tab_frame, bg="#ffffff")
                material_table_frame.pack(fill="both", expand=True, padx=20, pady=10)

                # Scrollbars
                tree_scroll_y = tk.Scrollbar(material_table_frame, orient="vertical")
                tree_scroll_y.pack(side="right", fill="y")

                tree_scroll_x = tk.Scrollbar(material_table_frame, orient="horizontal")
                tree_scroll_x.pack(side="bottom", fill="x")

                # Treeview
                material_tree = ttk.Treeview(
                    material_table_frame,
                    columns=("mat_id", "mat_nm", "mat_type", "mat_unit", "mat_desc", "date_created"),
                    show="headings",
                    yscrollcommand=tree_scroll_y.set,
                    xscrollcommand=tree_scroll_x.set
                )

                # Configure scrollbars
                tree_scroll_y.config(command=material_tree.yview)
                tree_scroll_x.config(command=material_tree.xview)

                # Define column headings
                material_tree.heading("mat_id", text="Material ID")
                material_tree.heading("mat_nm", text="Material Name")
                material_tree.heading("mat_type", text="Material Type")
                material_tree.heading("mat_unit", text="Material Unit")
                material_tree.heading("mat_desc", text="Material Description")
                material_tree.heading("date_created", text="Date Created")

                # Define column widths
                material_tree.column("mat_id", width=100, anchor="center")
                material_tree.column("mat_nm", width=150)
                material_tree.column("mat_type", width=120)
                material_tree.column("mat_unit", width=100, anchor="center")
                material_tree.column("mat_desc", width=200)
                material_tree.column("date_created", width=150, anchor="center")

                material_tree.pack(fill="both", expand=True)

                def load_material_data():
                    for row in material_tree.get_children():
                        material_tree.delete(row)

                    try:
                        conn = mysql.connector.connect(
                            host=self.db_host,
                            port=self.db_port,
                            user=self.db_user,
                            password=self.db_pass,
                            database=self.db_name
                        )
                        cursor = conn.cursor()
                        cursor.execute(
                            "SELECT mat_id, mat_nm, mat_type, mat_unit, mat_desc, date_created FROM material_dtl")
                        rows = cursor.fetchall()
                        conn.close()

                        for row in rows:
                            material_tree.insert("", "end", values=row)

                    except mysql.connector.Error as err:
                        messagebox.showerror("Database Error", f"Error: {err}")

                # Initial load
                load_material_data()

                # Refresh button
                refresh_btn = ttk.Button(tab_frame, text="Refresh", command=load_material_data)
                refresh_btn.pack(pady=10)

            elif tab_name == "Maintenance Request":
                maint_form_frame = tk.Frame(tab_frame, bg="#ffffff")
                maint_form_frame.pack(fill="both", expand=True, padx=20, pady=20)

                # Form title
                tk.Label(maint_form_frame, text="Submit Maintenance Request", font=("Arial", 14, "bold"),
                         bg="#ffffff").pack(pady=10)

                form_fields = tk.Frame(maint_form_frame, bg="#ffffff")
                form_fields.pack()

                # Fetch part list for dropdown
                try:
                    conn = mysql.connector.connect(
                        host=self.db_host,
                        port=self.db_port,
                        user=self.db_user,
                        password=self.db_pass,
                        database=self.db_name
                    )
                    cursor = conn.cursor()
                    cursor.execute("SELECT part_nm FROM maintenance_part_list")
                    part_list = [row[0] for row in cursor.fetchall()]
                    conn.close()
                except mysql.connector.Error as err:
                    messagebox.showerror("Database Error", f"Error: {err}")
                    part_list = []

                # Maintenance Part
                tk.Label(form_fields, text="Part:", bg="#ffffff").grid(row=0, column=0, sticky="e", padx=5, pady=5)
                part_var = tk.StringVar()
                part_menu = ttk.Combobox(form_fields, textvariable=part_var, values=part_list, state="readonly")
                part_menu.grid(row=0, column=1, padx=5, pady=5)

                # Maintenance Type
                tk.Label(form_fields, text="Type:", bg="#ffffff").grid(row=1, column=0, sticky="e", padx=5, pady=5)
                type_var = tk.StringVar()
                type_menu = ttk.Combobox(form_fields, textvariable=type_var, values=["heavy", "light"],
                                         state="readonly")
                type_menu.grid(row=1, column=1, padx=5, pady=5)

                # Maintenance Details
                tk.Label(form_fields, text="Details:", bg="#ffffff").grid(row=2, column=0, sticky="ne", padx=5, pady=5)
                desc_text = tk.Text(form_fields, height=4, width=30)
                desc_text.grid(row=2, column=1, padx=5, pady=5)

                # Maintenance Date
                from tkcalendar import DateEntry
                tk.Label(form_fields, text="Maintenance Date:", bg="#ffffff").grid(row=3, column=0, sticky="e", padx=5,pady=5)
                main_date = DateEntry(form_fields, date_pattern='yyyy-mm-dd')
                main_date.grid(row=3, column=1, padx=5, pady=5)

                # Request Date
                tk.Label(form_fields, text="Request Date:", bg="#ffffff").grid(row=4, column=0, sticky="e", padx=5,pady=5)
                req_date = DateEntry(form_fields, date_pattern='yyyy-mm-dd')
                req_date.grid(row=4, column=1, padx=5, pady=5)

                def generate_new_req_id():
                    try:
                        conn = mysql.connector.connect(
                            host=self.db_host,
                            port=self.db_port,
                            user=self.db_user,
                            password=self.db_pass,
                            database=self.db_name
                        )
                        cursor = conn.cursor()
                        cursor.execute(
                            "SELECT MAX(CAST(SUBSTRING(main_req_id, 4) AS UNSIGNED)) FROM maintenance_req_dtl")
                        max_id = cursor.fetchone()[0]
                        conn.close()
                        next_id = (max_id or 0) + 1
                        return f"REQ{next_id}"
                    except mysql.connector.Error as err:
                        messagebox.showerror("Database Error", f"Error generating Request ID: {err}")
                        return None

                def submit_maintenance_request():
                    req_id = generate_new_req_id()
                    part = part_var.get()
                    mtype = type_var.get()
                    desc = desc_text.get("1.0", "end").strip()
                    m_date = main_date.get()
                    r_date = req_date.get()

                    if not all([req_id, part, mtype, desc, m_date, r_date]):
                        messagebox.showwarning("Missing Info", "All fields are required.")
                        return

                    try:
                        conn = mysql.connector.connect(
                            host=self.db_host,
                            port=self.db_port,
                            user=self.db_user,
                            password=self.db_pass,
                            database=self.db_name
                        )
                        cursor = conn.cursor()
                        cursor.execute("""
                            INSERT INTO maintenance_req_dtl (main_req_id, main_part, main_type, main_desc, main_date, main_req_date)
                            VALUES (%s, %s, %s, %s, %s, %s)
                        """, (req_id, part, mtype, desc, m_date, r_date))
                        conn.commit()
                        conn.close()
                        messagebox.showinfo("Success", f"Request {req_id} submitted successfully.")
                        reset_form()

                    except mysql.connector.Error as err:
                        messagebox.showerror("Database Error", f"Error submitting request: {err}")

                def reset_form():
                    part_var.set('')
                    type_var.set('')
                    desc_text.delete("1.0", "end")
                    main_date.set_date('')
                    req_date.set_date('')


                submit_btn = tk.Button(maint_form_frame, text="➕ Submit Request", bg="#4CAF50", fg="white",
                                       font=("Arial", 10, "bold"), padx=10, pady=5, command=submit_maintenance_request)

                submit_btn.pack(pady=10)

                def refresh_maintenance_part_list():
                    try:
                        conn = mysql.connector.connect(
                            host=self.db_host,
                            port=self.db_port,
                            user=self.db_user,
                            password=self.db_pass,
                            database=self.db_name
                        )
                        cursor = conn.cursor()
                        cursor.execute("SELECT part_nm FROM maintenance_part_list")
                        updated_parts = [row[0] for row in cursor.fetchall()]
                        conn.close()

                        part_menu['values'] = updated_parts
                        part_var.set('')
                        messagebox.showinfo("Refreshed", "Part list has been refreshed.")
                    except mysql.connector.Error as err:
                        messagebox.showerror("Database Error", f"Error refreshing data: {err}")

                refresh_btn = tk.Button(maint_form_frame, text="🔄 Refresh Data", bg="#2196F3", fg="white",
                                        font=("Arial", 10, "bold"), padx=10, pady=5,command=refresh_maintenance_part_list)
                refresh_btn.pack(pady=(0, 10))


            elif tab_name == "Production Schedule":
                from datetime import timedelta

                schedule_frame = tk.Frame(tab_frame, bg="#ffffff")
                schedule_frame.pack(fill="both", expand=True, padx=20, pady=10)

                # --- Toolbar ---
                toolbar = tk.Frame(schedule_frame, bg="#f0f0f0")
                toolbar.pack(fill="x", pady=5)
                view_var = tk.StringVar(value="Week")
                selected_date = tk.StringVar(value=datetime.today().strftime("%Y-%m-%d"))

                def change_view(new_view):
                    view_var.set(new_view)
                    if new_view == "Day":
                        date_label.pack(side="left", padx=5)
                        date_entry.pack(side="left", padx=5)
                    else:
                        date_label.pack_forget()
                        date_entry.pack_forget()
                    load_schedule_grid()

                def shift_date(days):
                    current = datetime.strptime(selected_date.get(), "%Y-%m-%d")
                    new_date = current + timedelta(days=days)
                    selected_date.set(new_date.strftime("%Y-%m-%d"))
                    load_schedule_grid()

                # Date navigation
                #tk.Button(toolbar, text="<", command=lambda: shift_date(-7)).pack(side="left", padx=5)
                #tk.Label(toolbar, textvariable=selected_date).pack(side="left")
                #tk.Button(toolbar, text=">", command=lambda: shift_date(7)).pack(side="left", padx=5)

                for view_option in ["Day", "Week", "Month"]:
                    tk.Radiobutton(
                        toolbar,
                        text=view_option,
                        variable=view_var,
                        value=view_option,
                        command=lambda vo=view_option: change_view(vo)
                    ).pack(side="left", padx=10)

                # Date entry and label (only visible in Day view)
                date_label = tk.Label(toolbar, text="Select Date:")
                date_entry = tk.Entry(toolbar, textvariable=selected_date, width=12)

                # Bind Enter key to refresh the schedule
                date_entry.bind("<Return>", lambda e: load_schedule_grid())

                # Initially hide or show depending on view
                if view_var.get() == "Day":
                    date_label.pack(side="left", padx=5)
                    date_entry.pack(side="left", padx=5)

                # --- Canvas + Scrollbars ---
                canvas = tk.Canvas(schedule_frame, bg="white")
                h_scrollbar = tk.Scrollbar(schedule_frame, orient="horizontal", command=canvas.xview)
                v_scrollbar = tk.Scrollbar(schedule_frame, orient="vertical", command=canvas.yview)
                canvas.configure(yscrollcommand=v_scrollbar.set, xscrollcommand=h_scrollbar.set)
                v_scrollbar.pack(side="right", fill="y")
                h_scrollbar.pack(side="bottom", fill="x")
                canvas.pack(side="left", fill="both", expand=True)
                inner_frame = tk.Frame(canvas, bg="white")
                canvas.create_window((0, 0), window=inner_frame, anchor="nw")

                def on_configure(event):
                    canvas.configure(scrollregion=canvas.bbox("all"))
                inner_frame.bind("<Configure>", on_configure)

                # --- Schedule Grid Loader ---
                def load_schedule_grid():
                    for widget in inner_frame.winfo_children():
                        widget.destroy()

                    start_date = datetime.strptime(selected_date.get(), "%Y-%m-%d")
                    view = view_var.get()

                    if view == "Week":
                        dates = [start_date + timedelta(days=i) for i in range(7)]
                    elif view == "Day":
                        dates = [start_date]
                    else:  # Month
                        first_day = start_date.replace(day=1)
                        dates = [first_day + timedelta(days=i) for i in range(31)
                                 if (first_day + timedelta(days=i)).month == first_day.month]

                    times = [f"{hour:02d}:00" for hour in range(24)]  # hourly

                    # Headers
                    tk.Label(inner_frame, text="", bg="white", width=12, height=2).grid(row=0, column=0)
                    for idx, d in enumerate(dates):
                        tk.Label(inner_frame, text=d.strftime("%a\n%d %b"), bg="#f0f0f0", borderwidth=1,
                                 relief="solid", width=15, height=2).grid(row=0, column=idx + 1)

                    # Time column
                    for r, t in enumerate(times):
                        tk.Label(inner_frame, text=t, bg="#f9f9f9", width=12, height=3, borderwidth=1,
                                 relief="solid").grid(row=r + 1, column=0)

                    # Fetch schedule data
                    schedule_map = {}
                    try:
                        conn = mysql.connector.connect(
                            host=self.db_host,
                            port=self.db_port,
                            user=self.db_user,
                            password=self.db_pass,
                            database=self.db_name
                        )

                        cursor = conn.cursor()
                        cursor.execute("SELECT prod_dt, prod_tm, prod_nm, prod_level FROM production_schedule_dtl")

                        for row in cursor.fetchall():
                            date_str = row[0].strftime("%Y-%m-%d")
                            time_obj = (datetime.min + row[1]).time() if isinstance(row[1], timedelta) else row[1]
                            time_str = time_obj.strftime("%H:00")
                            schedule_map.setdefault((date_str, time_str), []).append((row[2], row[3]))
                        conn.close()

                    except mysql.connector.Error as err:
                        messagebox.showerror("Database Error", f"Error: {err}")
                        return

                    # Fill schedule grid
                    for c, d in enumerate(dates):
                        d_str = d.strftime("%Y-%m-%d")
                        for r, t in enumerate(times):
                            key = (d_str, t)
                            if key in schedule_map:
                                entries = schedule_map[key]
                                text = "\n".join(f"{nm} ({lvl})" for nm, lvl in entries)
                                bg = "#d0f0d0"
                            else:
                                text = ""
                                bg = "#ffffff"

                            tk.Label(inner_frame, text=text, bg=bg, width=30, height=3,
                                     borderwidth=1, relief="solid", anchor="nw", justify="left",
                                     padx=5, pady=5).grid(row=r + 1, column=c + 1)

                # Initial Load
                change_view(view_var.get())

            else:
                # Placeholder for other tabs
                label = tk.Label(
                    tab_frame,
                    text=description,
                    font=("Arial", 14),
                    bg="#ffffff",
                    anchor="w",
                    justify="left",
                    wraplength=800
                )
                label.pack(pady=20, padx=20, anchor="w")

    def show_inventory_tabs(self):
        from tkinter import ttk

        # Use the same custom style (shared with HR, Management, Finance)
        style = ttk.Style()
        style.theme_use('default')
        style.configure("TNotebook.Tab", padding=[20, 10], font=("Arial", 11, "bold"),
                        background="#d0d0d0", foreground="#333", borderwidth=1)
        style.map("TNotebook.Tab",
                  background=[("selected", "#4db8ff")],
                  foreground=[("selected", "#000")])

        notebook = ttk.Notebook(self.container, style="TNotebook")
        notebook.pack(expand=True, fill='both', padx=20, pady=10, ipady=100)

        tabs = {
            "Inventory Overview": "📦 Monitor total inventory, current availability, and valuation.",
            "Medication & Supply Management": "💊 Organize pharmaceutical items and medical supplies by category.",
            "Stock Movement Tracking": "🚚 Track inbound, outbound, and internal movement of inventory.",
            "Expiry Monitoring": "⏰ Identify items nearing expiration for timely usage or disposal.",
            "Inventory Analytics & Reports": "📈 Generate consumption reports, usage trends, and performance analytics.",
            "Reorder Alerts": "🔔 Set minimum stock thresholds and get alerts for restocking.",
            "Procurement Integration": "🛒 Connect inventory directly with purchasing and vendor modules.",
            "Storage Location Mapping": "🗺️ Visualize and manage stock by rooms, shelves, or bins."
        }

        for tab_name, placeholder_text in tabs.items():
            tab = tk.Frame(notebook, bg="#ffffff")
            notebook.add(tab, text=tab_name)

            label = tk.Label(tab, text=placeholder_text, font=("Arial", 16), bg="#ffffff",anchor="w", justify="left", wraplength=800)
            label.pack(pady=20, padx=20)

    def show_general_affairs_tabs(self):
        from tkinter import ttk

        # Tab style (reuse from previous sections)
        style = ttk.Style()
        style.theme_use('default')
        style.configure("TNotebook.Tab", padding=[20, 10], font=("Arial", 11, "bold"),
                        background="#d0d0d0", foreground="#333", borderwidth=1)
        style.map("TNotebook.Tab",
                  background=[("selected", "#4db8ff")],
                  foreground=[("selected", "#000")])

        notebook = ttk.Notebook(self.container, style="TNotebook")
        notebook.pack(expand=True, fill='both', padx=20, pady=10)

        tabs = {
            "Facility Maintenance": "🏢 Monitor and maintain buildings, utilities, and workspaces.",
            "Security & Safety Management": "🛡️ Oversee on-site security, emergency protocols, and safety compliance.",
            "Third-party Vendor Oversight": "🤝 Coordinate with outsourced cleaning, catering, and maintenance services.",
            "Transportation & Fleet Control": "🚐 Manage hospital/staff vehicles, scheduling, and maintenance.",
            "Asset & Equipment Tracking": "🔧 Track office equipment and non-medical assets used across departments.",
            "Waste Management & Cleaning": "🗑️ Handle waste segregation, disposal routines, and cleanliness policies.",
            "Workspace Allocation": "🪑 Organize office layouts, seating plans, and relocation logistics.",
            "Compliance & Licensing": "📋 Ensure adherence to legal and facility-related regulations and renewals."
        }

        for tab_name, placeholder_text in tabs.items():
            tab = tk.Frame(notebook, bg="#ffffff")
            notebook.add(tab, text=tab_name)

            label = tk.Label(tab, text=placeholder_text, font=("Arial", 16), bg="#ffffff",anchor="w", justify="left", wraplength=800)
            label.pack(pady=20, padx=20)

    def show_organization_chart_tabs(self):
        from tkinter import ttk
        import tkinter as tk

        # Apply tab styling
        style = ttk.Style()
        style.theme_use('default')
        style.configure("TNotebook.Tab", padding=[20, 10], font=("Arial", 11, "bold"),
                        background="#d0d0d0", foreground="#333", borderwidth=1)
        style.map("TNotebook.Tab",
                  background=[("selected", "#4db8ff")],
                  foreground=[("selected", "#000")])

        notebook = ttk.Notebook(self.container, style="TNotebook")
        notebook.pack(expand=True, fill='both', padx=20, pady=10)

        tabs = {
            "Department Structure": "🏢 Visualize the hospital/company hierarchy with all departments and reporting lines.",
            "Leadership Team": "👔 Overview of executive leaders, directors, and their responsibilities.",
            "Staff Roles & Functions": "🧑‍⚕️ Detailed description of roles across departments (doctors, admin, IT, etc.).",
            "Communication Flow": "🔁 Understand how information and decisions flow between levels and units.",
            "Organizational Policies": "📘 Guidelines defining authority, decision-making, and operational boundaries."
        }

        for tab_name, placeholder_text in tabs.items():
            tab = tk.Frame(notebook, bg="#ffffff")
            notebook.add(tab, text=tab_name)

            label = tk.Label(tab, text=placeholder_text, font=("Arial", 16), bg="#ffffff",
                             anchor="w", justify="left", wraplength=800)
            label.pack(pady=20, padx=20)

            if tab_name == "Department Structure":
                # Create Canvas for Department Structure
                canvas = tk.Canvas(tab, bg="#ffffff", height=400, width=800)
                canvas.pack(fill="both", expand=True)

                # Draw example department structure (organization chart)
                canvas.create_rectangle(300, 20, 500, 60, outline="black", width=2)  # CEO Box
                canvas.create_text(400, 40, text="CEO", font=("Arial", 14, "bold"))
                canvas.create_line(400, 60, 400, 100, arrow=tk.LAST)  # Line from CEO to COO
                canvas.create_rectangle(200, 100, 400, 140, outline="black", width=2)  # COO Box
                canvas.create_text(300, 120, text="COO", font=("Arial", 12))
                canvas.create_line(300, 140, 300, 180, arrow=tk.LAST)  # Line from COO to IT
                canvas.create_rectangle(100, 180, 300, 220, outline="black", width=2)  # IT Box
                canvas.create_text(200, 200, text="IT", font=("Arial", 12))
                canvas.create_line(500, 60, 500, 100, arrow=tk.LAST)  # Line from CEO to CFO
                canvas.create_rectangle(400, 100, 600, 140, outline="black", width=2)  # CFO Box
                canvas.create_text(500, 120, text="CFO", font=("Arial", 12))

            elif tab_name == "Leadership Team":
                # Add Canvas for Leadership Team
                canvas = tk.Canvas(tab, bg="#ffffff", height=400, width=800)
                canvas.pack(fill="both", expand=True)

                # Draw leadership team members
                canvas.create_rectangle(300, 20, 500, 60, outline="black", width=2)  # CEO Box
                canvas.create_text(400, 40, text="John Doe\n(CEO)", font=("Arial", 12))
                canvas.create_rectangle(100, 100, 300, 140, outline="black", width=2)  # COO Box
                canvas.create_text(200, 120, text="Jane Smith\n(COO)", font=("Arial", 12))
                canvas.create_rectangle(500, 100, 700, 140, outline="black", width=2)  # CFO Box
                canvas.create_text(600, 120, text="Sam Johnson\n(CFO)", font=("Arial", 12))
                canvas.create_line(400, 60, 400, 100, arrow=tk.LAST)  # Line from CEO to COO
                canvas.create_line(400, 60, 600, 100, arrow=tk.LAST)  # Line from CEO to CFO

            elif tab_name == "Staff Roles & Functions":
                # Create Canvas for Staff Roles & Functions
                canvas = tk.Canvas(tab, bg="#ffffff", height=400, width=800)
                canvas.pack(fill="both", expand=True)

                # Draw staff roles and their functions in boxes
                canvas.create_rectangle(100, 20, 300, 60, outline="black", width=2)  # Doctors Box
                canvas.create_text(200, 40, text="Doctors\nSpecialize in treatment & diagnosis", font=("Arial", 12))
                canvas.create_rectangle(350, 20, 550, 60, outline="black", width=2)  # Nurses Box
                canvas.create_text(450, 40, text="Nurses\nAssist with patient care & recovery", font=("Arial", 12))
                canvas.create_rectangle(100, 100, 300, 140, outline="black", width=2)  # HR Box
                canvas.create_text(200, 120, text="HR\nManages recruitment and employee relations", font=("Arial", 12))
                canvas.create_rectangle(350, 100, 550, 140, outline="black", width=2)  # IT Box
                canvas.create_text(450, 120, text="IT\nMaintains technology and infrastructure", font=("Arial", 12))
                canvas.create_line(200, 60, 200, 100, arrow=tk.LAST)  # Line between Doctors and HR
                canvas.create_line(450, 60, 450, 100, arrow=tk.LAST)  # Line between Nurses and IT

            elif tab_name == "Communication Flow":
                # Create Canvas for Communication Flow
                canvas = tk.Canvas(tab, bg="#ffffff", height=400, width=800)
                canvas.pack(fill="both", expand=True)

                # Draw communication flow diagram
                canvas.create_rectangle(100, 20, 300, 60, outline="black", width=2)  # CEO Box
                canvas.create_text(200, 40, text="CEO", font=("Arial", 12))
                canvas.create_rectangle(100, 100, 300, 140, outline="black", width=2)  # Department Heads Box
                canvas.create_text(200, 120, text="Department Heads", font=("Arial", 12))
                canvas.create_rectangle(100, 180, 300, 220, outline="black", width=2)  # Staff Box
                canvas.create_text(200, 200, text="Staff", font=("Arial", 12))
                canvas.create_line(200, 60, 200, 100, arrow=tk.LAST)  # Line from CEO to Department Heads
                canvas.create_line(200, 140, 200, 180, arrow=tk.LAST)  # Line from Department Heads to Staff
                canvas.create_rectangle(500, 20, 700, 60, outline="black", width=2)  # Feedback Box
                canvas.create_text(600, 40, text="Feedback", font=("Arial", 12))
                canvas.create_line(600, 60, 600, 100, arrow=tk.LAST)  # Line from Feedback to Department Heads

    def show_reporting_tools_tabs(self):
        from tkinter import ttk

        style = ttk.Style()
        style.theme_use('default')
        style.configure("TNotebook.Tab", padding=[20, 10], font=("Arial", 11, "bold"),
                        background="#d0d0d0", foreground="#333", borderwidth=1)
        style.map("TNotebook.Tab",
                  background=[("selected", "#4db8ff")],
                  foreground=[("selected", "#000")])

        notebook = ttk.Notebook(self.container, style="TNotebook")
        notebook.pack(expand=True, fill='both', padx=20, pady=10)

        tabs = {
            "Operational Reports": "📊 Generate daily/weekly/monthly operational summaries (appointments, discharges, etc.).",
            "Financial Reports": "💰 View financial summaries, billing overviews, and revenue trends.",
            "Patient Statistics": "👥 Track patient volume, demographics, and visit frequency.",
            "Staff Performance Reports": "📈 Evaluate performance metrics of staff/doctors (attendance, patient load, etc.).",
            "Inventory Reports": "📦 Analyze stock levels, consumption rates, and expiry logs.",
            "Custom Report Builder": "🧰 Build your own report using selected data sources and filters.",
            "Export & Print": "🖨️ Export reports to PDF, Excel, or print directly for distribution."
        }

        for tab_name, description in tabs.items():
            tab = tk.Frame(notebook, bg="#ffffff")
            notebook.add(tab, text=tab_name)

            label = tk.Label(tab, text=description, font=("Arial", 16), bg="#ffffff",anchor="w", justify="left", wraplength=800)
            label.pack(pady=20, padx=20)

    def show_monitoring_dashboard_tabs(self):
        from tkinter import ttk
        import tkinter as tk
        import mysql.connector
        import pandas as pd
        import matplotlib.pyplot as plt
        from tkcalendar import DateEntry
        from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg  # <-- REQUIRED!
        from PIL import Image, ImageTk
        from datetime import datetime
        import os
        from calendar import month_name

        style = ttk.Style()
        style.theme_use('default')
        style.configure("TNotebook.Tab", padding=[20, 10], font=("Arial", 11, "bold"),
                        background="#d0d0d0", foreground="#333", borderwidth=1)
        style.map("TNotebook.Tab",
                  background=[("selected", "#4db8ff")],
                  foreground=[("selected", "#000")])

        notebook = ttk.Notebook(self.container, style="TNotebook")
        notebook.pack(expand=True, fill='both', padx=20, pady=10)

        tabs = {
            "Production": "🏭 Monitor production volume, efficiency, and downtime across units.",
            "Employee Performance": "📈 Track performance metrics of employees across departments.",
            "Sales & Revenue": "💰 Monitor sales performance, revenue growth, and targets.",
            "Productivity Dashboard": "📊 Visualize productivity rates and compare team output.",
            "Customer Satisfaction Metrics": "😊 Track customer feedback, ratings, and support metrics.",
            "Operational Efficiency": "⚙️ Measure internal processes to optimize cost and time.",
            "Resource Allocation": "🔧 Ensure proper allocation of resources across projects and teams.",
            "Budget Compliance": "📉 Monitor actual spending against budgeted figures for each department.",
            "Real-Time Alerts": "🔔 Get immediate alerts for critical events such as delays or exceeding budgets."
        }

        for tab_name, description in tabs.items():
            tab = tk.Frame(notebook, bg="#ffffff")
            notebook.add(tab, text=tab_name)

            label = tk.Label(tab, text=description, font=("Arial", 16), bg="#ffffff",anchor="w", justify="left", wraplength=800)
            label.pack(pady=20, padx=20)

            if tab_name == "Employee Performance":
                # Add example content for "Employee Performance Monitoring" tab

                # Label for section heading
                heading_label = tk.Label(tab, text="Employee Performance Overview", font=("Arial", 18, "bold"),bg="#ffffff")
                heading_label.pack(pady=10)

                # Example employee data display
                employee_data = {
                    "John Doe": {"tasks_completed": 95, "attendance": 98, "performance_score": 90},
                    "Jane Smith": {"tasks_completed": 80, "attendance": 92, "performance_score": 85},
                    "Sam Johnson": {"tasks_completed": 70, "attendance": 85, "performance_score": 75}
                }

                # Create performance metrics for each employee
                for employee, metrics in employee_data.items():
                    employee_frame = tk.Frame(tab, bg="#ffffff")
                    employee_frame.pack(fill="x", padx=20, pady=10)

                    # Employee name
                    employee_name_label = tk.Label(employee_frame, text=employee, font=("Arial", 14, "bold"),bg="#ffffff")
                    employee_name_label.grid(row=0, column=0, padx=10)

                    # Tasks Completed
                    tasks_label = tk.Label(employee_frame, text=f"Tasks Completed: {metrics['tasks_completed']}%",font=("Arial", 12), bg="#ffffff")
                    tasks_label.grid(row=1, column=0, padx=10, sticky="w")

                    # Attendance Rate
                    attendance_label = tk.Label(employee_frame, text=f"Attendance: {metrics['attendance']}%",font=("Arial", 12), bg="#ffffff")
                    attendance_label.grid(row=2, column=0, padx=10, sticky="w")

                    # Performance Score
                    performance_label = tk.Label(employee_frame,text=f"Performance Score: {metrics['performance_score']}%",font=("Arial", 12), bg="#ffffff")
                    performance_label.grid(row=3, column=0, padx=10, sticky="w")

                    # Simulated Progress Bar for Task Completion
                    task_progress = ttk.Progressbar(employee_frame, length=200, mode="determinate", maximum=100,value=metrics['tasks_completed'])
                    task_progress.grid(row=1, column=1, padx=10)

                    # Simulated Progress Bar for Attendance
                    attendance_progress = ttk.Progressbar(employee_frame, length=200, mode="determinate", maximum=100,value=metrics['attendance'])
                    attendance_progress.grid(row=2, column=1, padx=10)

                    # Simulated Progress Bar for Performance Score
                    performance_progress = ttk.Progressbar(employee_frame, length=200, mode="determinate", maximum=100,value=metrics['performance_score'])
                    performance_progress.grid(row=3, column=1, padx=10)



            elif tab_name == "Production":

                heading_label = tk.Label(tab, text="Production Line Status Overview", font=("Arial", 18, "bold"),bg="#ffffff")
                heading_label.pack(pady=10)

                # Create sub-tabs for Plant 1, 2, and 3

                plant_notebook = ttk.Notebook(tab)
                plant_notebook.pack(fill="both", expand=True, padx=10, pady=10)

                def create_scrollable_frame(parent):
                    canvas = tk.Canvas(parent, bg="#ffffff", highlightthickness=0)
                    scrollbar = ttk.Scrollbar(parent, orient="vertical", command=canvas.yview)
                    scrollable_frame = tk.Frame(canvas, bg="#ffffff")

                    scrollable_frame.bind(
                        "<Configure>",
                        lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
                    )

                    canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
                    canvas.configure(yscrollcommand=scrollbar.set)
                    canvas.pack(side="left", fill="both", expand=True)
                    scrollbar.pack(side="right", fill="y")

                    return scrollable_frame

                # ----------------------------- PLANT 1 -----------------------------

                plant1_tab = tk.Frame(plant_notebook, bg="#ffffff")

                plant_notebook.add(plant1_tab, text="Plant 1")

                production_data_1 = {
                    "🚛 Vehicle Area": "Available",
                    "🏗️ Jaw Crusher": "Running",
                    "🔄 Conveyor 1 Status": "Running",
                    "🪣 Stone Chute 1 Status": "Full",
                    "🔓 Chute 1 Valve Status": "Open",
                    "🔁 Conveyor 2 Status": "Running",
                    "🪣 Stone Chute 2 Status": "Full",
                    "⚙️ Vibrating Feeder": "Running",
                    "🔁 Conveyor 3 Status": "Running",
                    "🪣 Stone Chute 3 Status": "Full",
                    "🔓 Chute 3 Valve Status": "Open",
                    "🔁 Conveyor 4 Status": "Running",
                    "🧺 Stone Mesh Screen 5 x 9 Status": "Running",
                    "🔁 Conveyor C/RUN Status": "Running",
                    "🪨 Stone Crusher 1": "Running",
                    "🔁 Conveyor CS Status": "Running",
                    "🪣 Stone Chute 4 Status": "Full",
                    "🔁 Conveyor C6 Status": "Running",
                    "🪣 Stone Chute 5 Status": "Full",
                    "🔁 Conveyor C7 Status": "Running",
                    "📦 Rock Box Status": "Full",
                    "🔁 Conveyor C8 Status": "Running",
                    "🪨 Stone Crusher 2": "Running",
                    "🔁 Conveyor C9 Status": "Running",
                    "🔁 Conveyor C10 Status": "Running",
                    "🧺 Stone Mesh Screen 7 x 16 Status": "Running",
                    "🔁 Conveyor C11 Status": "Running",
                    "🔄 Stone Chute Return Status": "Full",
                    "🔁 Conveyor 3/8 Status": "Running",
                    "🔁 Conveyor 3/4 Status": "Running",
                    "🔁 Conveyor QD Status": "Running",
                }

                boxes_frame_1 = create_scrollable_frame(plant1_tab)

                columns = 10  # number of columns per row
                for i, (label_text, status_value) in enumerate(production_data_1.items()):
                    row = i // columns
                    col = i % columns

                    box = tk.Frame(boxes_frame_1, width=160, height=120, bg="#f5f5f5", bd=1, relief="solid")  # Add this
                    box.grid(row=row, column=col, padx=5, pady=5)
                    box.grid_propagate(False)
                    box.pack_propagate(False)

                    emoji = label_text.split(" ")[0]
                    title = " ".join(label_text.split(" ")[1:])

                    tk.Label(box, text=emoji, font=("Arial", 26), bg="#f5f5f5").pack(pady=(5, 0))
                    tk.Label(box, text=title, font=("Arial", 10, "bold"), bg="#f5f5f5", wraplength=140,
                             justify="center").pack()
                    tk.Label(box, text=status_value, font=("Arial", 10), bg="#f5f5f5",
                             fg="#007700" if status_value in ["Running", "Full", "Open", "Available"] else "#aa0000",
                             wraplength=140, justify="center").pack(pady=5)

                # ----------------------------- PLANT 2 -----------------------------

                plant2_tab = tk.Frame(plant_notebook, bg="#ffffff")

                plant_notebook.add(plant2_tab, text="Plant 2")

                production_data_2 = {

                    "🏗️ Input Type and Weight": "Fine Gravel, 3 TON",
                    "🔄 Conveyor 1 Status": "Off",
                    "⚙️ Crusher Status": "Running",
                    "🔁 Conveyor 2 Status": "Running",
                    "🪣 Stone Bucket Status": "Empty",
                    "🔓 Bucket Valve Status": "Closed",
                    "🚛 Vehicle Area": "Not Available"
                }

                boxes_frame_2 = create_scrollable_frame(plant2_tab)

                columns = 8  # number of columns per row
                for i, (label_text, status_value) in enumerate(production_data_2.items()):
                    row = i // columns
                    col = i % columns

                    box = tk.Frame(boxes_frame_2, width=160, height=120, bg="#f5f5f5", bd=1, relief="solid")  # Add this
                    box.grid(row=row, column=col, padx=5, pady=5)
                    box.grid_propagate(False)
                    box.pack_propagate(False)

                    emoji = label_text.split(" ")[0]
                    title = " ".join(label_text.split(" ")[1:])

                    tk.Label(box, text=emoji, font=("Arial", 26), bg="#f5f5f5").pack(pady=(5, 0))
                    tk.Label(box, text=title, font=("Arial", 10, "bold"), bg="#f5f5f5", wraplength=140,
                             justify="center").pack()
                    tk.Label(box, text=status_value, font=("Arial", 10), bg="#f5f5f5",
                             fg="#007700" if status_value in ["Running", "Full", "Open", "Available"] else "#aa0000",
                             wraplength=140, justify="center").pack(pady=5)

                # ----------------------------- PLANT 3 -----------------------------

                plant3_tab = tk.Frame(plant_notebook, bg="#ffffff")

                plant_notebook.add(plant3_tab, text="Plant 3")

                production_data_3 = {
                    "🏗️ Input Type and Weight": "Large Boulder, 6 TON",
                    "🔄 Conveyor 1 Status": "Running",
                    "⚙️ Crusher Status": "Off",
                    "🔁 Conveyor 2 Status": "Off",
                    "🪣 Stone Bucket Status": "Full",
                    "🔓 Bucket Valve Status": "Open",
                    "🚛 Vehicle Area": "Available"
                }

                boxes_frame_3 = create_scrollable_frame(plant3_tab)

                columns = 8  # number of columns per row
                for i, (label_text, status_value) in enumerate(production_data_3.items()):
                    row = i // columns
                    col = i % columns

                    box = tk.Frame(boxes_frame_3, width=160, height=120, bg="#f5f5f5", bd=1, relief="solid")  # Add this
                    box.grid(row=row, column=col, padx=5, pady=5)
                    box.grid_propagate(False)
                    box.pack_propagate(False)

                    emoji = label_text.split(" ")[0]
                    title = " ".join(label_text.split(" ")[1:])

                    tk.Label(box, text=emoji, font=("Arial", 26), bg="#f5f5f5").pack(pady=(5, 0))
                    tk.Label(box, text=title, font=("Arial", 10, "bold"), bg="#f5f5f5", wraplength=140,
                             justify="center").pack()
                    tk.Label(box, text=status_value, font=("Arial", 10), bg="#f5f5f5",
                             fg="#007700" if status_value in ["Running", "Full", "Open", "Available"] else "#aa0000",
                             wraplength=140, justify="center").pack(pady=5)




            elif tab_name == "Sales & Revenue":

                # Scrollable Frame Setup

                canvas = tk.Canvas(tab, bg="#ffffff", highlightthickness=0)
                scrollbar = ttk.Scrollbar(tab, orient="vertical", command=canvas.yview)
                scrollable_frame = tk.Frame(canvas, bg="#ffffff")
                scrollable_frame.bind(
                    "<Configure>",
                    lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
                )
                canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
                canvas.configure(yscrollcommand=scrollbar.set)
                canvas.pack(side="left", fill="both", expand=True)
                scrollbar.pack(side="right", fill="y")

                def _on_mousewheel(event):
                    if str(canvas) in event.widget.tk.call('winfo', 'children', '.'):
                        canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

                try:

                    import mysql.connector
                    conn = mysql.connector.connect(
                        host=self.db_host,
                        port=self.db_port,
                        user=self.db_user,
                        password=self.db_pass,
                        database=self.db_name
                    )

                    cursor = conn.cursor(dictionary=True)
                    cursor = conn.cursor(dictionary=True)
                    cursor.execute("SELECT order_item_nm, order_amount, order_date FROM order_dtl")
                    records = cursor.fetchall()
                    cursor.close()
                    conn.close()
                    df = pd.DataFrame(records)

                    if not df.empty:
                        df["order_date"] = pd.to_datetime(df["order_date"])
                        total_orders = df["order_amount"].sum()
                        unique_items = df["order_item_nm"].nunique()
                        metrics = f"📦 Total Item Orders: {total_orders} | 🛍️ Unique Items: {unique_items}"
                        tk.Label(scrollable_frame, text=metrics, font=("Arial", 14), bg="#ffffff").pack(pady=10)
                        trend_var = tk.StringVar(value="Monthly")
                        chart_canvas = [None]

                        # Frame for radio buttons and dropdowns
                        selector_frame = tk.Frame(scrollable_frame, bg="#ffffff")
                        selector_frame.pack(pady=5)
                        tk.Label(selector_frame, text="View Trends by:", font=("Arial", 12), bg="#ffffff").pack(side="left")
                        trend_menu = ttk.OptionMenu(selector_frame, trend_var, trend_var.get(), "Monthly", "Weekly",command=lambda _: update_chart())
                        trend_menu.pack(side="left", padx=10)

                        # Month & Year selectors
                        month_selector_frame = tk.Frame(scrollable_frame, bg="#ffffff")
                        month_selector_frame.pack(pady=5)
                        tk.Label(month_selector_frame, text="Select Month:", bg="#ffffff", font=("Arial", 12)).pack(side="left")
                        tk.Label(month_selector_frame, text="Month:", bg="#ffffff", font=("Arial", 12)).pack(side="left", padx=(10, 2))
                        month_var = tk.StringVar(value=month_name[pd.Timestamp.today().month])
                        month_dropdown = ttk.Combobox(month_selector_frame, textvariable=month_var,values=list(month_name)[1:], width=10, state="readonly")
                        month_dropdown.pack(side="left", padx=5)
                        tk.Label(month_selector_frame, text="Year:", bg="#ffffff", font=("Arial", 12)).pack(side="left",padx=(10, 2))
                        year_var = tk.StringVar(value=str(pd.Timestamp.today().year))
                        year_dropdown = ttk.Combobox(month_selector_frame, textvariable=year_var,values=[str(y) for y in range(2020, 2031)], width=6,state="readonly")
                        year_dropdown.pack(side="left", padx=5)
                        chart_frame = tk.Frame(scrollable_frame, bg="#ffffff")
                        chart_frame.pack(pady=10)

                        def update_month_chart(*args):

                            try:
                                selected_month = list(month_name).index(month_var.get())
                                selected_year = int(year_var.get())
                                month_df = df[(df["order_date"].dt.month == selected_month) & (
                                            df["order_date"].dt.year == selected_year)]

                                for widget in chart_frame.winfo_children():
                                    widget.destroy()

                                if month_df.empty:
                                    tk.Label(chart_frame, text="No data available for selected month.",font=("Arial", 12), bg="#ffffff", fg="red").pack()
                                    return

                                month_start = pd.Timestamp(selected_year, selected_month, 1)
                                month_end = month_start + pd.offsets.MonthEnd(1)
                                all_weeks = pd.date_range(start=month_start, end=month_end, freq="W")
                                trend = month_df.set_index("order_date").resample("W")["order_amount"].sum()
                                trend = trend.reindex(all_weeks, fill_value=0)
                                fig, ax = plt.subplots(figsize=(9, 5))
                                ax.plot(trend.index, trend.values, marker="o", color="blue")
                                ax.set_title(f"Weekly Order Trends - {month_name[selected_month]} {selected_year}",fontsize=12)
                                ax.set_xticks(trend.index)
                                ax.set_xticklabels(trend.index.strftime('%b %d'), rotation=45, fontsize=10)
                                ax.set_ylabel("Total Ordered", fontsize=11)
                                ax.grid(True)
                                chart_canvas[0] = FigureCanvasTkAgg(fig, master=chart_frame)
                                chart_canvas[0].draw()
                                chart_canvas[0].get_tk_widget().pack()

                            except Exception as e:

                                tk.Label(chart_frame, text=f"Error: {e}", font=("Arial", 12), bg="#ffffff",fg="red").pack()

                        def update_chart(*args):

                            for widget in chart_frame.winfo_children():
                                widget.destroy()

                            trend_type = trend_var.get()
                            df_sorted = df.set_index("order_date").sort_index()

                            if trend_type == "Monthly":
                                trend = df_sorted.resample("ME")["order_amount"].sum()

                            else:
                                trend = df_sorted.resample("W")["order_amount"].sum()
                                all_weeks = pd.date_range(start=df_sorted.index.min(), end=df_sorted.index.max(),freq="W")
                                trend = trend.reindex(all_weeks, fill_value=0)

                            if trend.empty:
                                tk.Label(chart_frame, text="No data available for selected trend.", font=("Arial", 12),bg="#ffffff", fg="red").pack()
                                return

                            fig, ax = plt.subplots(figsize=(9, 5))
                            ax.plot(trend.index, trend.values, marker="o", color="blue")
                            year_text = f"Year: {trend.index.year.min()}" if trend.index.year.nunique() == 1 else f"Years: {trend.index.year.min()}–{trend.index.year.max()}"
                            ax.set_title(f"{trend_type} Order Trends\n{year_text}", fontsize=12)
                            xticks = trend.index[::2] if trend_type == "Weekly" else trend.index
                            ax.set_xticks(xticks)
                            ax.set_xticklabels(xticks.strftime('%b %d' if trend_type == "Weekly" else '%b'),
                                               rotation=45, fontsize=10)
                            ax.set_ylabel("Total Ordered", fontsize=11)
                            ax.grid(True)
                            chart_canvas[0] = FigureCanvasTkAgg(fig, master=chart_frame)
                            chart_canvas[0].draw()
                            chart_canvas[0].get_tk_widget().pack()

                        month_dropdown.bind("<<ComboboxSelected>>", update_month_chart)
                        year_dropdown.bind("<<ComboboxSelected>>", update_month_chart)

                        update_chart()
                        update_month_chart()

                    else:
                        tk.Label(scrollable_frame, text="No data available", font=("Arial", 12), bg="#ffffff").pack(pady=10)

                except Exception as e:

                    tk.Label(scrollable_frame, text=f"Database Error: {e}", font=("Arial", 12), fg="red",bg="#ffffff").pack(pady=10)


            elif tab_name == "Productivity Dashboard":
                heading_label = tk.Label(tab, text="Team Productivity Overview", font=("Arial", 18, "bold"),bg="#ffffff")
                heading_label.pack(pady=10)

                productivity_data = {
                    "Team A": {"tasks_completed": 90, "efficiency": 85, "output": 75},
                    "Team B": {"tasks_completed": 80, "efficiency": 78, "output": 70},
                    "Team C": {"tasks_completed": 70, "efficiency": 65, "output": 60}
                }

                for team, metrics in productivity_data.items():
                    team_frame = tk.Frame(tab, bg="#ffffff")
                    team_frame.pack(fill="x", padx=20, pady=10)

                    team_name_label = tk.Label(team_frame, text=team, font=("Arial", 14, "bold"), bg="#ffffff")
                    team_name_label.grid(row=0, column=0, padx=10)

                    tasks_label = tk.Label(team_frame, text=f"Tasks Completed: {metrics['tasks_completed']}%",font=("Arial", 12), bg="#ffffff")
                    tasks_label.grid(row=1, column=0, padx=10, sticky="w")

                    efficiency_label = tk.Label(team_frame, text=f"Efficiency: {metrics['efficiency']}%",font=("Arial", 12), bg="#ffffff")
                    efficiency_label.grid(row=2, column=0, padx=10, sticky="w")

                    output_label = tk.Label(team_frame, text=f"Output: {metrics['output']}%",font=("Arial", 12), bg="#ffffff")
                    output_label.grid(row=3, column=0, padx=10, sticky="w")

                    tasks_progress = ttk.Progressbar(team_frame, length=200, mode="determinate", maximum=100,value=metrics['tasks_completed'])
                    tasks_progress.grid(row=1, column=1, padx=10)

                    efficiency_progress = ttk.Progressbar(team_frame, length=200, mode="determinate", maximum=100,value=metrics['efficiency'])
                    efficiency_progress.grid(row=2, column=1, padx=10)

                    output_progress = ttk.Progressbar(team_frame, length=200, mode="determinate", maximum=100,value=metrics['output'])
                    output_progress.grid(row=3, column=1, padx=10)


            elif tab_name == "Customer Satisfaction Metrics":
                heading_label = tk.Label(tab, text="Customer Satisfaction Overview", font=("Arial", 18, "bold"),bg="#ffffff")
                heading_label.pack(pady=10)

                satisfaction_data = {
                    "Customer Feedback": {"rating": 4.5, "reviews": 120},
                    "Support Response Time": {"time": 2.3},  # in hours
                    "Customer Retention": {"rate": 80}  # in percentage
                }

                feedback_label = tk.Label(tab,text=f"Average Feedback Rating: {satisfaction_data['Customer Feedback']['rating']}/5 from {satisfaction_data['Customer Feedback']['reviews']} reviews",font=("Arial", 14), bg="#ffffff")
                feedback_label.pack(pady=10)

                support_label = tk.Label(tab,text=f"Average Support Response Time: {satisfaction_data['Support Response Time']['time']} hours",font=("Arial", 14), bg="#ffffff")
                support_label.pack(pady=10)

                retention_label = tk.Label(tab,text=f"Customer Retention Rate: {satisfaction_data['Customer Retention']['rate']}%",font=("Arial", 14), bg="#ffffff")
                retention_label.pack(pady=10)

                # Progress bar for retention rate
                retention_progress = ttk.Progressbar(tab, length=400, mode="determinate", maximum=100,value=satisfaction_data['Customer Retention']['rate'])
                retention_progress.pack(pady=10)


            elif tab_name == "Operational Efficiency":

                heading_label = tk.Label(tab, text="Operational Efficiency Overview", font=("Arial", 18, "bold"),bg="#ffffff")
                heading_label.pack(pady=10)

                efficiency_data = {
                    "Production Cost": {"cost": 30000, "target": 25000},
                    "Time Efficiency": {"efficiency": 85},  # in percentage
                    "Resource Utilization": {"utilization": 90}  # in percentage
                }

                cost_label = tk.Label(tab,text=f"Production Cost: ${efficiency_data['Production Cost']['cost']} (Target: ${efficiency_data['Production Cost']['target']})",font=("Arial", 14), bg="#ffffff")
                cost_label.pack(pady=10)

                efficiency_label = tk.Label(tab,text=f"Time Efficiency: {efficiency_data['Time Efficiency']['efficiency']}%",font=("Arial", 14), bg="#ffffff")
                efficiency_label.pack(pady=10)

                utilization_label = tk.Label(tab,text=f"Resource Utilization: {efficiency_data['Resource Utilization']['utilization']}%",font=("Arial", 14), bg="#ffffff")
                utilization_label.pack(pady=10)

                # Progress bars for operational efficiency

                cost_progress = ttk.Progressbar(tab, length=400, mode="determinate",maximum=efficiency_data['Production Cost']['target'],value=efficiency_data['Production Cost']['cost'])
                cost_progress.pack(pady=10)

                efficiency_progress = ttk.Progressbar(tab, length=400, mode="determinate", maximum=100,value=efficiency_data['Time Efficiency']['efficiency'])
                efficiency_progress.pack(pady=10)
                utilization_progress = ttk.Progressbar(tab, length=400, mode="determinate", maximum=100,value=efficiency_data['Resource Utilization']['utilization'])
                utilization_progress.pack(pady=10)

    def show_create_order_page(self):
        from tkinter import ttk
        import datetime
        from tkcalendar import DateEntry

        for widget in self.container.winfo_children():
            widget.destroy()
        self.container.unbind_all("<MouseWheel>")

        tk.Label(self.container, text="📝 Create Order", font=("Arial", 18, "bold")).pack(pady=10)

        form_frame = tk.Frame(self.container, bg="#ffffff", padx=20, pady=20)
        form_frame.pack(padx=20, pady=20, fill="both", expand=True)

        # Database connection
        try:
            conn = mysql.connector.connect(
                host=self.db_host,
                port=self.db_port,
                user=self.db_user,
                password=self.db_pass,
                database=self.db_name
            )
            cursor = conn.cursor()

            # Fetch item and service lists
            cursor.execute("SELECT itm_id, itm_nm FROM product_itm_dtl")
            items = cursor.fetchall()
            item_dict = {name: id for id, name in items}

            cursor.execute("SELECT srv_id, srv_nm FROM product_srv_dtl")
            services = cursor.fetchall()
            service_dict = {name: id for id, name in services}

            cursor.close()
            conn.close()

        except mysql.connector.Error as err:
            messagebox.showerror("Database Error", f"An error occurred:\n{err}")
            return

        item_names = [""] + list(item_dict.keys())
        service_names = [""] + list(service_dict.keys())

        # Variables
        item_var = tk.StringVar(value="")
        item_code_var = tk.StringVar()
        service_var = tk.StringVar(value="")
        service_code_var = tk.StringVar()

        # Labels and widgets - Item
        item_label = tk.Label(form_frame, text="Select Item:")
        item_label.grid(row=0, column=0, sticky="w")
        item_combo = ttk.Combobox(form_frame, textvariable=item_var, values=item_names, state="readonly")
        item_combo.grid(row=0, column=1, sticky="ew", pady=5)

        item_code_label = tk.Label(form_frame, text="Item Code:")
        item_code_label.grid(row=1, column=0, sticky="w")
        item_code_entry = tk.Entry(form_frame, textvariable=item_code_var, state="readonly")
        item_code_entry.grid(row=1, column=1, sticky="ew", pady=5)

        # Labels and widgets - Service
        service_label = tk.Label(form_frame, text="Select Service:")
        service_label.grid(row=2, column=0, sticky="w")
        service_combo = ttk.Combobox(form_frame, textvariable=service_var, values=service_names, state="readonly")
        service_combo.grid(row=2, column=1, sticky="ew", pady=5)

        service_code_label = tk.Label(form_frame, text="Service Code:")
        service_code_label.grid(row=3, column=0, sticky="w")
        service_code_entry = tk.Entry(form_frame, textvariable=service_code_var, state="readonly")
        service_code_entry.grid(row=3, column=1, sticky="ew", pady=5)

        # Dynamic form visibility
        def update_form_visibility(*args):
            selected_item = item_var.get()
            selected_service = service_var.get()

            item_code_var.set(item_dict.get(selected_item, ""))
            service_code_var.set(service_dict.get(selected_service, ""))

            if selected_item and not selected_service:
                # Show only item fields
                item_label.grid()
                item_combo.grid()
                item_code_label.grid()
                item_code_entry.grid()

                service_label.grid_remove()
                service_combo.grid_remove()
                service_code_label.grid_remove()
                service_code_entry.grid_remove()

            elif selected_service and not selected_item:
                # Show only service fields
                service_label.grid()
                service_combo.grid()
                service_code_label.grid()
                service_code_entry.grid()

                item_label.grid_remove()
                item_combo.grid_remove()
                item_code_label.grid_remove()
                item_code_entry.grid_remove()

            else:
                # Show both
                item_label.grid()
                item_combo.grid()
                item_code_label.grid()
                item_code_entry.grid()
                service_label.grid()
                service_combo.grid()
                service_code_label.grid()
                service_code_entry.grid()

        item_combo.bind("<<ComboboxSelected>>", update_form_visibility)
        service_combo.bind("<<ComboboxSelected>>", update_form_visibility)

        # Other Fields
        tk.Label(form_frame, text="Amount:").grid(row=4, column=0, sticky="w")
        amount_entry = tk.Entry(form_frame)
        amount_entry.grid(row=4, column=1, sticky="ew", pady=5)

        tk.Label(form_frame, text="Unit:").grid(row=5, column=0, sticky="w")
        unit_var = tk.StringVar()
        unit_combo = ttk.Combobox(form_frame, textvariable=unit_var, values=["KG", "TON"], state="readonly")
        unit_combo.grid(row=5, column=1, sticky="ew", pady=5)

        tk.Label(form_frame, text="Expected Payment Date:").grid(row=6, column=0, sticky="w")
        expected_date = DateEntry(form_frame, width=18, background="darkblue", foreground="white", borderwidth=2,date_pattern='yyyy-mm-dd')
        expected_date.set_date(datetime.date.today())
        expected_date.grid(row=6, column=1, sticky="ew", pady=5)

        tk.Label(form_frame, text="Order Date:").grid(row=7, column=0, sticky="w")
        order_date = DateEntry(form_frame, width=18, background="darkblue", foreground="white", borderwidth=2,date_pattern='yyyy-mm-dd')
        order_date.set_date(datetime.date.today())
        order_date.grid(row=7, column=1, sticky="ew", pady=5)

        def submit_order():
            item_id = item_dict.get(item_var.get(), "")
            item_name = item_var.get()
            service_id = service_dict.get(service_var.get(), "")
            service_name = service_var.get()
            amount = amount_entry.get()
            unit = unit_var.get()
            expected = expected_date.get()
            order = order_date.get()
            user_name = self.username

            if not (item_id or service_id):
                messagebox.showerror("Validation Error", "Please select either an item or a service.")
                return

            try:
                conn = mysql.connector.connect(
                    host=self.db_host,
                    port=self.db_port,
                    user=self.db_user,
                    password=self.db_pass,
                    database=self.db_name
                )
                cursor = conn.cursor()
                today_str = datetime.datetime.now().strftime('%Y%m%d')
                cursor.execute("SELECT MAX(order_id) FROM order_dtl WHERE order_id LIKE %s", (today_str + '%',))
                max_id = cursor.fetchone()[0]

                if max_id:
                    next_suffix = int(str(max_id)[-3:]) + 1
                else:
                    next_suffix = 1

                new_order_id = f"{today_str}{next_suffix:03d}"

                insert_query = """
                    INSERT INTO order_dtl 
                    (order_id, order_cus_nm, order_item_id, order_item_nm, order_service_id, order_service_nm, 
                     order_amount, order_unit, order_ex_payment, order_date)
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                """
                cursor.execute(insert_query,
                               (new_order_id, user_name, item_id, item_name, service_id, service_name, amount, unit,
                                expected, order))

                conn.commit()
                cursor.close()
                conn.close()

                messagebox.showinfo("Success", f"Order {new_order_id} successfully created.")
            except mysql.connector.Error as err:
                messagebox.showerror("Database Error", f"An error occurred:\n{err}")

        submit_btn = tk.Button(form_frame, text="Submit Order", command=submit_order, bg="#4CAF50", fg="white",
                               font=("Arial", 12, "bold"))
        submit_btn.grid(row=8, columnspan=2, pady=15)

        for i in range(2):
            form_frame.grid_columnconfigure(i, weight=1)

        # Initial visibility
        update_form_visibility()

    def show_user_dashboard_page(self):
        from tkinter import ttk

        # Clear and reset container
        for widget in self.container.winfo_children():
            widget.destroy()

        # Create styled tab notebook
        style = ttk.Style()
        style.theme_use('default')
        style.configure("TNotebook.Tab", padding=[20, 10], font=("Arial", 11, "bold"),
                        background="#dddddd", foreground="#333", borderwidth=1)
        style.map("TNotebook.Tab",
                  background=[("selected", "#66ccff")],
                  foreground=[("selected", "#000")])

        notebook = ttk.Notebook(self.container, style="TNotebook")
        notebook.pack(expand=True, fill="both", padx=20, pady=20)

        tabs = {
            "Homepage": "🏠 Welcome to your dashboard. Quick links and summary go here.",
            "Available Products": "📦 Browse the list of available materials and items.",
            "Buy Materials": "🛒 Purchase raw materials for your projects.",
            "Buy Project": "💼 View and buy full project packages.",
            "Profile": "👤 Manage your personal account information.",
            "Payment Information": "💳 View and update your payment methods and history.",
            "Order Tracking": "🚚 Track the status of your material and project orders."
        }

        for tab_name, tab_description in tabs.items():
            tab = tk.Frame(notebook, bg="#ffffff")
            notebook.add(tab, text=tab_name)

            if tab_name == "Homepage":
                tk.Label(tab, text="🏠 Homepage", font=("Arial", 16, "bold"), bg="#ffffff").pack(pady=10)
                tk.Label(tab, text=tab_description, font=("Arial", 12), bg="#ffffff").pack(pady=5)

            elif tab_name == "Available Products":
                tk.Label(tab, text="📦 Available Products", font=("Arial", 16, "bold"), bg="#ffffff").pack(pady=10)
                tk.Label(tab, text=tab_description, font=("Arial", 12), bg="#ffffff").pack(pady=5)

            elif tab_name == "Buy Materials":
                tk.Label(tab, text="🛒 Buy Materials", font=("Arial", 16, "bold"), bg="#ffffff").pack(pady=10)
                tk.Label(tab, text=tab_description, font=("Arial", 12), bg="#ffffff").pack(pady=5)

            elif tab_name == "Buy Project":
                tk.Label(tab, text="💼 Buy Project", font=("Arial", 16, "bold"), bg="#ffffff").pack(pady=10)
                tk.Label(tab, text=tab_description, font=("Arial", 12), bg="#ffffff").pack(pady=5)

            elif tab_name == "Profile":
                tk.Label(tab, text="👤 Profile", font=("Arial", 16, "bold"), bg="#ffffff").pack(pady=10)
                tk.Label(tab, text=tab_description, font=("Arial", 12), bg="#ffffff").pack(pady=5)

            elif tab_name == "Payment Information":
                tk.Label(tab, text="💳 Payment Information", font=("Arial", 16, "bold"), bg="#ffffff").pack(pady=10)
                tk.Label(tab, text=tab_description, font=("Arial", 12), bg="#ffffff").pack(pady=5)

            elif tab_name == "Order Tracking":
                tk.Label(tab, text="🚚 Order Tracking", font=("Arial", 16, "bold"), bg="#ffffff").pack(pady=10)
                tk.Label(tab, text=tab_description, font=("Arial", 12), bg="#ffffff").pack(pady=5)

            else:
                tk.Label(tab, text="📁 Unknown Tab", font=("Arial", 16, "bold"), bg="#ffffff").pack(pady=10)
                tk.Label(tab, text="This tab is not yet implemented.", font=("Arial", 12), bg="#ffffff").pack(pady=5)

    def show_main_menu(self):
        self.clear_frame()

        tk.Label(self.container, text=f"👋 Welcome, {self.username} ({self.role})",
                 font=("Arial", 14), bg="#f0f0f0", anchor="w").pack(anchor="w", padx=10)

        title = tk.Label(self.container, text="🏥 Corporate Management System", font=("Arial", 20, "bold"), bg="#f0f0f0")
        title.pack(pady=(0, 10))

        if self.db_connected:
            tk.Label(self.container, text="🟢 Database Connected", fg="green", font=("Arial", 12, "bold"),
                     bg="#f0f0f0").pack()

        canvas = tk.Canvas(self.container, bg="#f0f0f0", highlightthickness=0)
        scrollbar = tk.Scrollbar(self.container, orient="vertical", command=canvas.yview)
        canvas.configure(yscrollcommand=scrollbar.set)

        # Define the scroll_frame here
        scroll_frame = tk.Frame(canvas)

        scroll_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=scroll_frame, anchor="nw")
        canvas.configure(xscrollcommand=scrollbar.set)

        canvas.pack(side=tk.LEFT, fill="both", expand=True)
        scrollbar.pack(side=tk.RIGHT, fill="y")

        # Define role-based access
        role_department_access = {
            "1001": ["Monitoring Dashboard", "Human Resource Management", "Project Management", "Product Management",
                     "Finance and Accounting", "Purchasing", "Production Department", "Inventory", "General Affairs", "Organization Chart",
                     "Reporting Tools", "Database Settings", "User Dashboard", "Create Order", "Order History"],
            "1011": ["Finance and Accounting", "Reporting Tools"],
            "1010": ["Human Resource Management)", "Reporting Tools"],
            "1013": ["Purchasing", "Reporting Tools"],
            "1012": ["General Affairs", "Reporting Tools"],
            "1002": ["Inventory"],
            "1008": ["Monitoring Dashboard", "Inventory", "Organization Chart"],
            "1009": ["Monitoring Dashboard", "Inventory", "Organization Chart"],
            "1003": ["Monitoring Dashboard", "Inventory", "Organization Chart", "Project Management"],
            "1014": ["User Dashboard", "Create Order", "Order History"],
            "1015": ["User Dashboard", "Create Order", "Order History"]
        }

        # Filter departments based on user role
        allowed_departments = role_department_access.get(self.role_id, ["Monitoring Dashboard"])

        # 🔔 Show warning if role is not recognized (i.e. fallback was used)
        if self.role_id not in role_department_access:
            messagebox.showwarning("Access Limited", f"Role '{self.role_id}' has limited access.")

        for index, department in enumerate(allowed_departments):
            row = index // 8
            column = index % 8

            cell = tk.Frame(scroll_frame, bg="#f0f0f0", padx=10, pady=10)
            cell.grid(row=row, column=column)

            btn_frame = tk.Frame(cell, width=180, height=130, bg="#ffffff", highlightbackground="#ccc",highlightthickness=1)
            btn_frame.pack_propagate(False)
            btn_frame.pack()

            icon = tk.Label(btn_frame, text=department_icons.get(department, ""), font=("Arial", 30), bg="#ffffff")
            icon.pack(pady=(10, 5))

            if department == "Database Settings":
                cmd = self.show_database_settings_page
            else:
                cmd = lambda d=department: self.show_department_page(d)

            btn = tk.Button(btn_frame, text=department, wraplength=120, bg="#007acc", fg="white",font=("Arial", 10, "bold"), command=cmd)
            btn.pack(fill="both", expand=True, padx=10, pady=(0, 10))

    def show_department_page(self, department):
        self.clear_frame()

        tk.Label(self.container, text=f"👋 Welcome, {self.username} ({self.role})",font=("Arial", 14), bg="#f0f0f0", anchor="w").pack(anchor="w", pady=(0, 5), padx=10)

        title = tk.Label(self.container, text=department, font=("Arial", 22, "bold"), bg="#f0f0f0")
        title.pack(pady=(0, 20))

        if department == "Human Resource Management":
            self.show_hr_tabs()
        elif department == "Project Management":
            self.show_management_tabs()
        elif department == "Product Management":
            self.show_product_management_tabs()
        elif department == "Finance and Accounting":
            self.show_finance_tabs()
        elif department == "Purchasing":
            self.show_purchasing_tabs()
        elif department == "Production Department":
            self.show_production_tabs()
        elif department == "Inventory":
            self.show_inventory_tabs()
        elif department == "General Affairs":
            self.show_general_affairs_tabs()
        elif department == "Organization Chart":
            self.show_organization_chart_tabs()
        elif department == "Reporting Tools":
            self.show_reporting_tools_tabs()
        elif department == "Monitoring Dashboard":
            self.show_monitoring_dashboard_tabs()
        elif department == "Create Order":
            self.show_create_order_page()
        elif department == "User Dashboard":
            self.show_user_dashboard_page()
        elif department == "Order History":
            self.show_order_history()
        else:
            label = tk.Label(self.container, text=f"Welcome to {department}",font=("Arial", 14), bg="#f0f0f0")
            label.pack(pady=(0, 20))

        back_button = tk.Button(self.container, text="⬅ Back to Main Menu", bg="#ff6b6b", fg="white",font=("Arial", 12), command=self.show_main_menu)
        back_button.pack()

    def show_database_settings_page(self):
        self.clear_frame()

        tk.Label(self.container, text=f"👋 Welcome, {self.username} ({self.role})", font=("Arial", 14), bg="#f0f0f0",anchor="w").pack(anchor="w", pady=(0, 5), padx=10)

        title = tk.Label(self.container, text="🛠️ Database Settings", font=("Arial", 22, "bold"), bg="#f0f0f0")
        title.pack(pady=(0, 10))

        if self.db_connected:
            tk.Label(self.container, text="🟢 Database Connected", fg="green", font=("Arial", 12, "bold"),bg="#f0f0f0").pack()

        form = tk.Frame(self.container, bg="#f0f0f0")
        form.pack()

        # Host
        tk.Label(form, text="Host", font=("Arial", 12), bg="#f0f0f0").grid(row=0, column=0, sticky="e", padx=10, pady=5)
        self.host_entry = tk.Entry(form, font=("Arial", 12))
        self.host_entry.insert(0, self.db_host)
        self.host_entry.grid(row=0, column=1, padx=10, pady=5)

        # Port
        tk.Label(form, text="Port", font=("Arial", 12), bg="#f0f0f0").grid(row=1, column=0, sticky="e", padx=10, pady=5)
        self.port_entry = tk.Entry(form, font=("Arial", 12))
        self.port_entry.insert(0, self.db_port)
        self.port_entry.grid(row=1, column=1, padx=10, pady=5)

        # Username
        tk.Label(form, text="Username", font=("Arial", 12), bg="#f0f0f0").grid(row=2, column=0, sticky="e", padx=10,pady=5)
        self.db_user_entry = tk.Entry(form, font=("Arial", 12))
        self.db_user_entry.insert(0, self.db_user)
        self.db_user_entry.grid(row=2, column=1, padx=10, pady=5)

        # Password
        tk.Label(form, text="Password", font=("Arial", 12), bg="#f0f0f0").grid(row=3, column=0, sticky="e", padx=10,pady=5)
        self.db_pass_entry = tk.Entry(form, font=("Arial", 12), show="*")
        self.db_pass_entry.insert(0, self.db_pass)
        self.db_pass_entry.grid(row=3, column=1, padx=10, pady=5)

        # Database Name
        tk.Label(form, text="Database Name", font=("Arial", 12), bg="#f0f0f0").grid(row=4, column=0, sticky="e",padx=10, pady=5)
        self.db_name_entry = tk.Entry(form, font=("Arial", 12))
        self.db_name_entry.insert(0, self.db_name)
        self.db_name_entry.grid(row=4, column=1, padx=10, pady=5)

        # Connect Button
        connect_btn = tk.Button(form, text="Connect", bg="#28a745", fg="white", font=("Arial", 12, "bold"),command=self.connect_to_database)
        connect_btn.grid(row=5, columnspan=2, pady=20)

        back_button = tk.Button(self.container, text="⬅ Back to Main Menu", bg="#ff6b6b", fg="white",font=("Arial", 12), command=self.show_main_menu)
        back_button.pack()

    def connect_to_database(self):
        # Fetch from entries
        host = self.host_entry.get()
        port = self.port_entry.get()
        username = self.db_user_entry.get()
        password = self.db_pass_entry.get()
        dbname = self.db_name_entry.get()

        # Store in instance
        self.db_host = host
        self.db_port = port
        self.db_user = username
        self.db_pass = password
        self.db_name = dbname

        try:
            import mysql.connector
            conn = mysql.connector.connect(
                host=host,
                port=port,
                user=username,
                password=password,
                database=dbname
            )
            conn.close()
            self.db_connected = True
            messagebox.showinfo("Database Connection", f"✅ Connected to '{dbname}' at {host}:{port} as '{username}'")
        except Exception as e:
            self.db_connected = False
            messagebox.showerror("Connection Failed", f"❌ Failed to connect: {str(e)}")

        self.show_database_settings_page()


if __name__ == "__main__":
    root = tk.Tk()
    app = CompanyManagementSystem(root)
    root.mainloop()
