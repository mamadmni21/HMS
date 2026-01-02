import tkinter as tk
from tkinter import messagebox, ttk
from datetime import datetime, timedelta
from PIL import Image, ImageTk


department_icons = {
    "Monitoring Dashboard": "📊",
    "HR Department": "👥",
    "Management": "🏢",
    "Finance": "🛒",
    "Inventory": "📦",
    "General Affairs": "📋",
    "Patients Data": "🧑‍⚕️",
    "Doctors & Staff Data": "👨‍⚕️",
    "Database Settings": "🛠️"
}

class HospitalManagementSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Hospital Management System")
        self.root.geometry("1820x720")
        self.root.configure(bg="#f0f0f0")

        self.subscription_end_date = datetime.now() + timedelta(days=365)
        self.timer_label = None
        self.username = ""
        self.role = ""
        self.db_connected = False  # Track DB connection status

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

        tk.Label(login_frame, text="Login", font=("Arial", 20, "bold"), bg="#f0f0f0").grid(row=0, columnspan=2, pady=10)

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

        if username == "mamadmni" and password == "mamad21":
            self.username = username
            self.role = "Developer"
            self.show_main_menu()
        else:
            messagebox.showerror("Login Failed", "Invalid username or password.")

    def setup_top_bar(self):
        top_frame = tk.Frame(self.root)
        top_frame.pack(fill=tk.X, pady=10, padx=10)

        # Check if username is set, otherwise show 'Guest'
        # username_display = self.username if self.username else 'Guest'
        # tk.Label(top_frame, text=f"Logged in as: {username_display}", font=("Arial", 12)).pack(side=tk.LEFT)

        timer_frame = tk.Frame(top_frame)
        timer_frame.pack(side=tk.RIGHT)

        self.timer_label = tk.Label(timer_frame, text="", fg="green", font=("Arial", 12, "bold"))
        self.timer_label.pack(side=tk.LEFT)

        settings_icon = tk.Button(timer_frame, text="⚙️", command=self.open_timer_settings)
        settings_icon.pack(side=tk.LEFT, padx=5)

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

        tk.Button(settings_window, text="Extend", command=extend_subscription).grid(row=3, column=0, columnspan=2, pady=10)

    def setup_image_area(self, parent_frame):
        # Create the image canvas only for the login page
        image_frame = tk.Frame(parent_frame, width=300, height=300, bd=2, relief=tk.SUNKEN)
        image_frame.grid(row=4, columnspan=2, pady=20)

        self.image_canvas = tk.Canvas(image_frame, width=300, height=300)
        self.image_canvas.pack()

        try:
            image = Image.open("img/login_sys.jpg")  # Replace with your image path
            image = image.resize((300, 300))
            self.photo = ImageTk.PhotoImage(image)
            self.image_canvas.create_image(0, 0, anchor="nw", image=self.photo)
        except:
            self.image_canvas.create_text(250, 200, text="Image Area (300x300)", font=("Arial", 12))



    def show_hr_tabs(self):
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
            "Employee List": "📋 List of all employees and details.",
            "Attendance": "🕒 Track daily attendance and leaves.",
            "Training & Development": "📚 Track training programs and employee development.",
            "Payroll": "💰 Manage salaries and payment history.",
            "Recruitment": "🧾 Manage job postings and applications."
        }

        for tab_name, placeholder_text in tabs.items():
            tab = tk.Frame(notebook, bg="#ffffff")
            notebook.add(tab, text=tab_name)

            label = tk.Label(tab, text=placeholder_text, font=("Arial", 14), bg="#ffffff", anchor="w", justify="left",
                             wraplength=800)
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
            "Appointment Scheduling": "📅 Manage doctor appointments and scheduling.",
            "Consultant Management": "👨‍⚕️ Track consultants and their availability.",
            "Patient Registration": "📝 Register new patients and update records.",
            "Patient Help Desk": "🆘 Assist patients with queries and navigation.",
            "Radiology": "🩻 Manage radiology requests and results.",
            "Billing & Invoicing": "💳 Generate and manage patient bills and payments.",
            "Laboratory Pathology": "🔬 Handle lab tests, reports, and results.",
            "OPD Management": "🚑 Manage outpatient department workflow.",
            "IPD Management": "🏨 Manage in-patient admissions and records.",
            "Electronic Medical Record": "🗂️ View and manage EMRs of patients."
        }

        for tab_name, placeholder_text in tabs.items():
            tab = tk.Frame(notebook, bg="#ffffff")
            notebook.add(tab, text=tab_name)

            label = tk.Label(tab, text=placeholder_text, font=("Arial", 14), bg="#ffffff", wraplength=800,
                             justify="left")
            label.pack(pady=20, padx=20, anchor="w")

    def show_finance_tabs(self):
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
            "Revenue Cycle Management": "💸 Manage all steps from patient intake to payment collection.",
            "Budgeting & Forecasting": "📊 Plan financials and predict future trends in funding and expenses.",
            "Cost Containment Strategy": "💼 Optimize spending to reduce operational costs.",
            "Healthcare Reimbursement Models": "🏥 Analyze different payer models and reimbursement structures."
        }

        for tab_name, placeholder_text in tabs.items():
            tab = tk.Frame(notebook, bg="#ffffff")
            notebook.add(tab, text=tab_name)

            label = tk.Label(tab, text=placeholder_text, font=("Arial", 18), bg="#ffffff", anchor="w", justify="left",
                             wraplength=800)
            label.pack(pady=20, padx=20)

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
        notebook.pack(expand=True, fill='both', padx=20, pady=10)

        tabs = {
            "Inventory & Medication Management": "💊 Manage medical inventory and drug stocks efficiently.",
            "Inventory Tracking": "📦 Track real-time movement of stock within the facility.",
            "History & Reporting": "📝 View inventory usage history and generate reports.",
            "Planning & Forecasting": "📈 Predict inventory needs based on historical trends.",
            "Real-Time Visibility": "🔍 Monitor current stock levels in real-time.",
            "Notifications": "🔔 Get alerts on low stock or expiration.",
            "Third-party Integrations": "🔗 Integrate with external systems like suppliers and logistics."
        }

        for tab_name, placeholder_text in tabs.items():
            tab = tk.Frame(notebook, bg="#ffffff")
            notebook.add(tab, text=tab_name)

            label = tk.Label(tab, text=placeholder_text, font=("Arial", 16), bg="#ffffff",
                             anchor="w", justify="left", wraplength=800)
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
            "Facility Management": "🏢 Oversee the maintenance and management of hospital facilities.",
            "Security Unit Management": "🛡️ Manage hospital security operations, teams, and protocols.",
            "Third-party Unit": "🤝 Oversee third-party service providers and contractors.",
            "Transportation Unit": "🚐 Manage ambulances, patient transport, and staff shuttles."
        }

        for tab_name, placeholder_text in tabs.items():
            tab = tk.Frame(notebook, bg="#ffffff")
            notebook.add(tab, text=tab_name)

            label = tk.Label(tab, text=placeholder_text, font=("Arial", 16), bg="#ffffff",
                             anchor="w", justify="left", wraplength=800)
            label.pack(pady=20, padx=20)

    def show_patients_data_tabs(self):
        from tkinter import ttk

        # Apply tab styling
        style = ttk.Style()
        style.theme_use('default')
        style.configure("TNotebook.Tab", padding=[20, 10], font=("Arial", 11, "bold"),
                        background="#d0d0d0", foreground="#333", borderwidth=1)
        style.map("TNotebook.Tab",
                  background=[("selected", "#4db8ff")],  # Light blue for selected
                  foreground=[("selected", "#000")])

        notebook = ttk.Notebook(self.container, style="TNotebook")
        notebook.pack(expand=True, fill='both', padx=20, pady=10)

        tabs = {
            "Patient List": "📋 View and manage all registered patients.",
            "Patient Details": "🔍 View patient biodata, contact, and medical history.",
            "Medical Records": "📄 Access and update patients' medical treatment records."
        }

        for tab_name, placeholder_text in tabs.items():
            tab = tk.Frame(notebook, bg="#ffffff")
            notebook.add(tab, text=tab_name)

            label = tk.Label(tab, text=placeholder_text, font=("Arial", 16), bg="#ffffff",
                             anchor="w", justify="left", wraplength=800)
            label.pack(pady=20, padx=20)

    def show_doctors_staff_tabs(self):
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
            "Doctor List": "🩺 View list of all registered doctors.",
            "Staff List": "👨‍💼 View list of all hospital staff.",
            "Doctor Details": "📄 Access and edit detailed doctor profiles.",
            "Staff Details": "📋 Access and edit detailed staff information.",
            "Manage Doctor": "⚙️ Assign schedules, departments, and roles to doctors.",
            "Manage Staff": "🛠️ Assign tasks and departments to hospital staff.",
            "Request New Doctor/Staff": "📨 Submit new hiring or partnership requests."
        }

        for tab_name, description in tabs.items():
            tab = tk.Frame(notebook, bg="#ffffff")
            notebook.add(tab, text=tab_name)

            label = tk.Label(tab, text=description, font=("Arial", 16), bg="#ffffff",
                             anchor="w", justify="left", wraplength=800)
            label.pack(pady=20, padx=20)

    def show_main_menu(self):
        self.clear_frame()

        tk.Label(self.container, text=f"👋 Welcome, {self.username} ({self.role})",
                 font=("Arial", 14), bg="#f0f0f0", anchor="w").pack(anchor="w", padx=10)

        title = tk.Label(self.container, text="🏥 Hospital Management System", font=("Arial", 20, "bold"), bg="#f0f0f0")
        title.pack(pady=(0, 10))

        if self.db_connected:
            tk.Label(self.container, text="🟢 Database Connected", fg="green", font=("Arial", 12, "bold"), bg="#f0f0f0").pack()

        canvas = tk.Canvas(self.container, bg="#f0f0f0", highlightthickness=0)
        scrollbar = tk.Scrollbar(self.container, orient="horizontal", command=canvas.xview)
        scroll_frame = tk.Frame(canvas, bg="#f0f0f0")

        scroll_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=scroll_frame, anchor="nw")
        canvas.configure(xscrollcommand=scrollbar.set)

        canvas.pack(fill="both", expand=True)
        scrollbar.pack(fill="x")

        for index, department in enumerate(department_icons):
            cell = tk.Frame(scroll_frame, bg="#f0f0f0", padx=10, pady=10)
            cell.grid(row=0, column=index)

            btn_frame = tk.Frame(cell, width=180, height=130, bg="#ffffff", highlightbackground="#ccc", highlightthickness=1)
            btn_frame.pack_propagate(False)
            btn_frame.pack()

            icon = tk.Label(btn_frame, text=department_icons[department], font=("Arial", 30), bg="#ffffff")
            icon.pack(pady=(10, 5))

            if department == "Database Settings":
                cmd = self.show_database_settings_page
            else:
                cmd = lambda d=department: self.show_department_page(d)

            btn = tk.Button(btn_frame, text=department, wraplength=120, bg="#007acc", fg="white",
                            font=("Arial", 10, "bold"), command=cmd)
            btn.pack(fill="both", expand=True, padx=10, pady=(0, 10))

    def show_department_page(self, department):
        self.clear_frame()

        tk.Label(self.container, text=f"👋 Welcome, {self.username} ({self.role})",
                 font=("Arial", 14), bg="#f0f0f0", anchor="w").pack(anchor="w", pady=(0, 5), padx=10)

        title = tk.Label(self.container, text=department, font=("Arial", 22, "bold"), bg="#f0f0f0")
        title.pack(pady=(0, 20))

        if department == "HR Department":
            self.show_hr_tabs()
        elif department == "Management":
            self.show_management_tabs()
        elif department == "Finance":
            self.show_finance_tabs()
        elif department == "Inventory":
            self.show_inventory_tabs()
        elif department == "General Affairs":
            self.show_general_affairs_tabs()
        elif department == "Patients Data":
            self.show_patients_data_tabs()
        elif department == "Doctors & Staff Data":
            self.show_doctors_staff_tabs()
        else:
            label = tk.Label(self.container, text=f"Welcome to {department}",
                             font=("Arial", 14), bg="#f0f0f0")
            label.pack(pady=(0, 20))

        back_button = tk.Button(self.container, text="⬅ Back to Main Menu", bg="#ff6b6b", fg="white",
                                font=("Arial", 12), command=self.show_main_menu)
        back_button.pack()

    def show_database_settings_page(self):
        self.clear_frame()

        tk.Label(self.container, text=f"👋 Welcome, {self.username} ({self.role})", font=("Arial", 14), bg="#f0f0f0",
                 anchor="w").pack(anchor="w", pady=(0, 5), padx=10)

        title = tk.Label(self.container, text="🛠️ Database Settings", font=("Arial", 22, "bold"), bg="#f0f0f0")
        title.pack(pady=(0, 10))

        if self.db_connected:
            tk.Label(self.container, text="🟢 Database Connected", fg="green", font=("Arial", 12, "bold"), bg="#f0f0f0").pack()

        form = tk.Frame(self.container, bg="#f0f0f0")
        form.pack()

        # Host
        tk.Label(form, text="Host", font=("Arial", 12), bg="#f0f0f0").grid(row=0, column=0, sticky="e", padx=10, pady=5)
        self.host_entry = tk.Entry(form, font=("Arial", 12))
        self.host_entry.insert(0, "localhost")
        self.host_entry.grid(row=0, column=1, padx=10, pady=5)

        # Port
        tk.Label(form, text="Port", font=("Arial", 12), bg="#f0f0f0").grid(row=1, column=0, sticky="e", padx=10, pady=5)
        self.port_entry = tk.Entry(form, font=("Arial", 12))
        self.port_entry.insert(0, "3306")
        self.port_entry.grid(row=1, column=1, padx=10, pady=5)

        # Username
        tk.Label(form, text="Username", font=("Arial", 12), bg="#f0f0f0").grid(row=2, column=0, sticky="e", padx=10, pady=5)
        self.db_user_entry = tk.Entry(form, font=("Arial", 12))
        self.db_user_entry.grid(row=2, column=1, padx=10, pady=5)

        # Password
        tk.Label(form, text="Password", font=("Arial", 12), bg="#f0f0f0").grid(row=3, column=0, sticky="e", padx=10, pady=5)
        self.db_pass_entry = tk.Entry(form, font=("Arial", 12), show="*")
        self.db_pass_entry.grid(row=3, column=1, padx=10, pady=5)

        # Database Name
        tk.Label(form, text="Database Name", font=("Arial", 12), bg="#f0f0f0").grid(row=4, column=0, sticky="e", padx=10, pady=5)
        self.db_name_entry = tk.Entry(form, font=("Arial", 12))
        self.db_name_entry.grid(row=4, column=1, padx=10, pady=5)

        # Connect Button
        connect_btn = tk.Button(form, text="Connect", bg="#28a745", fg="white", font=("Arial", 12, "bold"),
                                command=self.connect_to_database)
        connect_btn.grid(row=5, columnspan=2, pady=20)

        back_button = tk.Button(self.container, text="⬅ Back to Main Menu", bg="#ff6b6b", fg="white",
                                font=("Arial", 12), command=self.show_main_menu)
        back_button.pack()

    def connect_to_database(self):
        host = self.host_entry.get()
        port = self.port_entry.get()
        username = self.db_user_entry.get()
        password = self.db_pass_entry.get()
        dbname = self.db_name_entry.get()

        # Here you can add actual DB connection logic
        self.db_connected = True
        print(f"Connecting to DB '{dbname}' at {host}:{port} with user '{username}'")
        messagebox.showinfo("Database Connection", f"Connected to '{dbname}' at {host}:{port} as {username}")
        self.show_database_settings_page()  # Refresh the page with status

if __name__ == "__main__":
    root = tk.Tk()
    app = HospitalManagementSystem(root)
    root.mainloop()
