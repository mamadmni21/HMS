import tkinter as tk
from tkinter import messagebox, ttk
from datetime import datetime, timedelta
from PIL import Image, ImageTk
import mysql.connector

department_icons = {
    "Monitoring Dashboard": "📊",
    "HR Department": "👥",
    "Management": "🏢",
    "Product Management": "📁",
    "Finance and Accounting": "🛒",
    "Purchasing": "🛍️",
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
        self.root.title("Company Management System")
        self.root.geometry("1820x820")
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

        tk.Label(login_frame, text="Company Management System (CMS) Login", font=("Arial", 20, "bold"),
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
            "Employee Directory": "📋 View and manage employee profiles, roles, and contact information.",
            "Attendance & Leave Management": "🕒 Track attendance, shifts, time-offs, and leave balances.",
            "Recruitment & Onboarding": "🧾 Post job openings, track applicants, and onboard new hires.",
            "Training & Development": "📚 Plan and record employee upskilling, courses, and certifications.",
            "Performance Appraisal": "📈 Conduct and track employee evaluations, feedback, and goals.",
            "Payroll & Compensation": "💰 Manage salary structures, payment history, and bonuses.",
            "Benefits Administration": "🎁 Handle insurance, health plans, allowances, and other perks.",
            "Disciplinary Actions": "⚠️ Record and manage employee warnings, violations, and resolutions.",
            "HR Policies & Documents": "📑 Store policies, employee handbooks, and contracts."
        }

        for tab_name, placeholder_text in tabs.items():
            tab = tk.Frame(notebook, bg="#ffffff")
            notebook.add(tab, text=tab_name)

            label = tk.Label(tab, text=placeholder_text, font=("Arial", 14), bg="#ffffff",
                             anchor="w", justify="left", wraplength=800)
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
            "Company Overview": "🏢 View and manage key organizational details, structure, and objectives.",
            "Strategic Planning": "📈 Set goals, KPIs, and long-term strategies for business growth.",
            "Department Oversight": "📋 Monitor performance and reporting across all departments.",
            "Staffing & Roles": "👥 Define and assign responsibilities across management levels.",
            "Meeting & Agenda Tracking": "🗓️ Schedule and record meetings, decisions, and follow-ups.",
            "Policy Management": "📚 Organize internal policies, compliance protocols, and handbooks.",
            "Internal Communication": "💬 Enable announcements, messages, and cross-department updates.",
            "Business Intelligence": "📊 Use analytics to support data-driven executive decisions.",
            "Compliance & Legal": "⚖️ Track company-wide compliance, regulations, and legal obligations.",
            "Company Assets": "💼 Monitor facilities, equipment, and other company-owned assets."
        }

        for tab_name, placeholder_text in tabs.items():
            tab = tk.Frame(notebook, bg="#ffffff")
            notebook.add(tab, text=tab_name)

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

            label = tk.Label(tab, text=placeholder_text, font=("Arial", 14), bg="#ffffff",
                             anchor="w", justify="left", wraplength=800)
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
        refresh_btn = tk.Button(self.container, text="🔄 Refresh Data", command=load_data, bg="#2196F3", fg="white",
                                font=("Arial", 11, "bold"))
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
                        tk.Label(section_frame_rcm, text="Customer Name").grid(row=0, column=0, sticky="e", padx=10,
                                                                               pady=5)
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

                        tk.Label(section_frame_rcm, text="Expected Payment Date").grid(row=5, column=0, sticky="e",
                                                                                       padx=10,
                                                                                       pady=5)
                        expected_payment = DateEntry(section_frame_rcm, width=16, background='darkblue',
                                                     foreground='white',
                                                     date_pattern='yyyy-mm-dd')
                        expected_payment.grid(row=5, column=1, padx=10, pady=5)
                        expected_payment.set_date(datetime.today())

                        tk.Label(section_frame_rcm, text="Order Date").grid(row=6, column=0, sticky="e", padx=10,
                                                                            pady=5)
                        order_date_widget = DateEntry(section_frame_rcm, width=16, background='darkblue',
                                                      foreground='white',
                                                      date_pattern='yyyy-mm-dd')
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
                }

                # Buyer Account
                # buyer_tab = tab  # reuse the already created tab frame

                for section_title_buyer, section_text in buyer_sections.items():
                    section_frame_buyer = tk.Frame(inner_notebook_buyer, bg="white")
                    inner_notebook_buyer.add(section_frame_buyer, text=section_title_buyer)

                    if section_title_buyer == "Add New Buyer":
                        tk.Label(section_frame_buyer, text="Buyer Name:", bg="#ffffff", font=("Arial", 12)).grid(row=0,
                                                                                                                 column=0,
                                                                                                                 padx=10,
                                                                                                                 pady=10,
                                                                                                                 sticky="w")
                        buyer_name_entry = tk.Entry(section_frame_buyer, font=("Arial", 12))
                        buyer_name_entry.grid(row=0, column=1, padx=10, pady=10)

                        tk.Label(section_frame_buyer, text="Buyer Type:", bg="#ffffff", font=("Arial", 12)).grid(row=1,
                                                                                                                 column=0,
                                                                                                                 padx=10,
                                                                                                                 pady=10,
                                                                                                                 sticky="w")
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
            "Supplier Management": "🏬 Maintain supplier profiles, contacts, and ratings.",
            "Quotation Comparison": "📊 Compare quotations from various vendors for cost-efficiency.",
            "Purchase Orders": "🛒 Generate and track official purchase orders.",
            "Delivery Tracking": "🚚 Monitor supplier deliveries and expected arrival dates.",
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

            label = tk.Label(tab, text=placeholder_text, font=("Arial", 16), bg="#ffffff",
                             anchor="w", justify="left", wraplength=800)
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

            label = tk.Label(tab, text=description, font=("Arial", 16), bg="#ffffff",
                             anchor="w", justify="left", wraplength=800)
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

            label = tk.Label(tab, text=description, font=("Arial", 16), bg="#ffffff",
                             anchor="w", justify="left", wraplength=800)
            label.pack(pady=20, padx=20)

            if tab_name == "Employee Performance":
                # Add example content for "Employee Performance Monitoring" tab

                # Label for section heading
                heading_label = tk.Label(tab, text="Employee Performance Overview", font=("Arial", 18, "bold"),
                                         bg="#ffffff")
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
                    employee_name_label = tk.Label(employee_frame, text=employee, font=("Arial", 14, "bold"),
                                                   bg="#ffffff")
                    employee_name_label.grid(row=0, column=0, padx=10)

                    # Tasks Completed
                    tasks_label = tk.Label(employee_frame, text=f"Tasks Completed: {metrics['tasks_completed']}%",
                                           font=("Arial", 12), bg="#ffffff")
                    tasks_label.grid(row=1, column=0, padx=10, sticky="w")

                    # Attendance Rate
                    attendance_label = tk.Label(employee_frame, text=f"Attendance: {metrics['attendance']}%",
                                                font=("Arial", 12), bg="#ffffff")
                    attendance_label.grid(row=2, column=0, padx=10, sticky="w")

                    # Performance Score
                    performance_label = tk.Label(employee_frame,
                                                 text=f"Performance Score: {metrics['performance_score']}%",
                                                 font=("Arial", 12), bg="#ffffff")
                    performance_label.grid(row=3, column=0, padx=10, sticky="w")

                    # Simulated Progress Bar for Task Completion
                    task_progress = ttk.Progressbar(employee_frame, length=200, mode="determinate", maximum=100,
                                                    value=metrics['tasks_completed'])
                    task_progress.grid(row=1, column=1, padx=10)

                    # Simulated Progress Bar for Attendance
                    attendance_progress = ttk.Progressbar(employee_frame, length=200, mode="determinate", maximum=100,
                                                          value=metrics['attendance'])
                    attendance_progress.grid(row=2, column=1, padx=10)

                    # Simulated Progress Bar for Performance Score
                    performance_progress = ttk.Progressbar(employee_frame, length=200, mode="determinate", maximum=100,
                                                           value=metrics['performance_score'])
                    performance_progress.grid(row=3, column=1, padx=10)



            elif tab_name == "Production":

                heading_label = tk.Label(tab, text="Production Line Status Overview", font=("Arial", 18, "bold"),
                                         bg="#ffffff")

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
                        tk.Label(selector_frame, text="View Trends by:", font=("Arial", 12), bg="#ffffff").pack(
                            side="left")
                        trend_menu = ttk.OptionMenu(selector_frame, trend_var, trend_var.get(), "Monthly", "Weekly",
                                                    command=lambda _: update_chart())
                        trend_menu.pack(side="left", padx=10)

                        # Month & Year selectors
                        month_selector_frame = tk.Frame(scrollable_frame, bg="#ffffff")
                        month_selector_frame.pack(pady=5)
                        tk.Label(month_selector_frame, text="Select Month:", bg="#ffffff", font=("Arial", 12)).pack(
                            side="left")
                        tk.Label(month_selector_frame, text="Month:", bg="#ffffff", font=("Arial", 12)).pack(
                            side="left", padx=(10, 2))
                        month_var = tk.StringVar(value=month_name[pd.Timestamp.today().month])
                        month_dropdown = ttk.Combobox(month_selector_frame, textvariable=month_var,
                                                      values=list(month_name)[1:], width=10, state="readonly")
                        month_dropdown.pack(side="left", padx=5)
                        tk.Label(month_selector_frame, text="Year:", bg="#ffffff", font=("Arial", 12)).pack(side="left",
                                                                                                            padx=(
                                                                                                            10, 2))
                        year_var = tk.StringVar(value=str(pd.Timestamp.today().year))
                        year_dropdown = ttk.Combobox(month_selector_frame, textvariable=year_var,
                                                     values=[str(y) for y in range(2020, 2031)], width=6,
                                                     state="readonly")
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
                                    tk.Label(chart_frame, text="No data available for selected month.",
                                             font=("Arial", 12), bg="#ffffff", fg="red").pack()
                                    return

                                month_start = pd.Timestamp(selected_year, selected_month, 1)
                                month_end = month_start + pd.offsets.MonthEnd(1)
                                all_weeks = pd.date_range(start=month_start, end=month_end, freq="W")
                                trend = month_df.set_index("order_date").resample("W")["order_amount"].sum()
                                trend = trend.reindex(all_weeks, fill_value=0)
                                fig, ax = plt.subplots(figsize=(9, 5))
                                ax.plot(trend.index, trend.values, marker="o", color="blue")
                                ax.set_title(f"Weekly Order Trends - {month_name[selected_month]} {selected_year}",
                                             fontsize=12)
                                ax.set_xticks(trend.index)
                                ax.set_xticklabels(trend.index.strftime('%b %d'), rotation=45, fontsize=10)
                                ax.set_ylabel("Total Ordered", fontsize=11)
                                ax.grid(True)
                                chart_canvas[0] = FigureCanvasTkAgg(fig, master=chart_frame)
                                chart_canvas[0].draw()
                                chart_canvas[0].get_tk_widget().pack()

                            except Exception as e:

                                tk.Label(chart_frame, text=f"Error: {e}", font=("Arial", 12), bg="#ffffff",
                                         fg="red").pack()

                        def update_chart(*args):

                            for widget in chart_frame.winfo_children():
                                widget.destroy()

                            trend_type = trend_var.get()
                            df_sorted = df.set_index("order_date").sort_index()

                            if trend_type == "Monthly":
                                trend = df_sorted.resample("ME")["order_amount"].sum()

                            else:
                                trend = df_sorted.resample("W")["order_amount"].sum()
                                all_weeks = pd.date_range(start=df_sorted.index.min(), end=df_sorted.index.max(),
                                                          freq="W")
                                trend = trend.reindex(all_weeks, fill_value=0)

                            if trend.empty:
                                tk.Label(chart_frame, text="No data available for selected trend.", font=("Arial", 12),
                                         bg="#ffffff", fg="red").pack()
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
                        tk.Label(scrollable_frame, text="No data available", font=("Arial", 12), bg="#ffffff").pack(
                            pady=10)

                except Exception as e:

                    tk.Label(scrollable_frame, text=f"Database Error: {e}", font=("Arial", 12), fg="red",
                             bg="#ffffff").pack(pady=10)


            elif tab_name == "Productivity Dashboard":
                heading_label = tk.Label(tab, text="Team Productivity Overview", font=("Arial", 18, "bold"),
                                         bg="#ffffff")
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

                    tasks_label = tk.Label(team_frame, text=f"Tasks Completed: {metrics['tasks_completed']}%",
                                           font=("Arial", 12), bg="#ffffff")
                    tasks_label.grid(row=1, column=0, padx=10, sticky="w")

                    efficiency_label = tk.Label(team_frame, text=f"Efficiency: {metrics['efficiency']}%",
                                                font=("Arial", 12), bg="#ffffff")
                    efficiency_label.grid(row=2, column=0, padx=10, sticky="w")

                    output_label = tk.Label(team_frame, text=f"Output: {metrics['output']}%",
                                            font=("Arial", 12), bg="#ffffff")
                    output_label.grid(row=3, column=0, padx=10, sticky="w")

                    tasks_progress = ttk.Progressbar(team_frame, length=200, mode="determinate", maximum=100,
                                                     value=metrics['tasks_completed'])
                    tasks_progress.grid(row=1, column=1, padx=10)

                    efficiency_progress = ttk.Progressbar(team_frame, length=200, mode="determinate", maximum=100,
                                                          value=metrics['efficiency'])
                    efficiency_progress.grid(row=2, column=1, padx=10)

                    output_progress = ttk.Progressbar(team_frame, length=200, mode="determinate", maximum=100,
                                                      value=metrics['output'])
                    output_progress.grid(row=3, column=1, padx=10)


            elif tab_name == "Customer Satisfaction Metrics":
                heading_label = tk.Label(tab, text="Customer Satisfaction Overview", font=("Arial", 18, "bold"),
                                         bg="#ffffff")
                heading_label.pack(pady=10)

                satisfaction_data = {
                    "Customer Feedback": {"rating": 4.5, "reviews": 120},
                    "Support Response Time": {"time": 2.3},  # in hours
                    "Customer Retention": {"rate": 80}  # in percentage
                }

                feedback_label = tk.Label(tab,
                                          text=f"Average Feedback Rating: {satisfaction_data['Customer Feedback']['rating']}/5 from {satisfaction_data['Customer Feedback']['reviews']} reviews",
                                          font=("Arial", 14), bg="#ffffff")
                feedback_label.pack(pady=10)

                support_label = tk.Label(tab,
                                         text=f"Average Support Response Time: {satisfaction_data['Support Response Time']['time']} hours",
                                         font=("Arial", 14), bg="#ffffff")
                support_label.pack(pady=10)

                retention_label = tk.Label(tab,
                                           text=f"Customer Retention Rate: {satisfaction_data['Customer Retention']['rate']}%",
                                           font=("Arial", 14), bg="#ffffff")
                retention_label.pack(pady=10)

                # Progress bar for retention rate
                retention_progress = ttk.Progressbar(tab, length=400, mode="determinate", maximum=100,
                                                     value=satisfaction_data['Customer Retention']['rate'])
                retention_progress.pack(pady=10)


            elif tab_name == "Operational Efficiency":

                heading_label = tk.Label(tab, text="Operational Efficiency Overview", font=("Arial", 18, "bold"),
                                         bg="#ffffff")

                heading_label.pack(pady=10)

                efficiency_data = {

                    "Production Cost": {"cost": 30000, "target": 25000},

                    "Time Efficiency": {"efficiency": 85},  # in percentage

                    "Resource Utilization": {"utilization": 90}  # in percentage

                }

                cost_label = tk.Label(tab,
                                      text=f"Production Cost: ${efficiency_data['Production Cost']['cost']} (Target: ${efficiency_data['Production Cost']['target']})",

                                      font=("Arial", 14), bg="#ffffff")

                cost_label.pack(pady=10)

                efficiency_label = tk.Label(tab,
                                            text=f"Time Efficiency: {efficiency_data['Time Efficiency']['efficiency']}%",

                                            font=("Arial", 14), bg="#ffffff")

                efficiency_label.pack(pady=10)

                utilization_label = tk.Label(tab,
                                             text=f"Resource Utilization: {efficiency_data['Resource Utilization']['utilization']}%",

                                             font=("Arial", 14), bg="#ffffff")

                utilization_label.pack(pady=10)

                # Progress bars for operational efficiency

                cost_progress = ttk.Progressbar(tab, length=400, mode="determinate",
                                                maximum=efficiency_data['Production Cost']['target'],

                                                value=efficiency_data['Production Cost']['cost'])

                cost_progress.pack(pady=10)

                efficiency_progress = ttk.Progressbar(tab, length=400, mode="determinate", maximum=100,

                                                      value=efficiency_data['Time Efficiency']['efficiency'])

                efficiency_progress.pack(pady=10)

                utilization_progress = ttk.Progressbar(tab, length=400, mode="determinate", maximum=100,

                                                       value=efficiency_data['Resource Utilization']['utilization'])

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
        expected_date = DateEntry(form_frame, width=18, background="darkblue", foreground="white", borderwidth=2,
                                  date_pattern='yyyy-mm-dd')
        expected_date.set_date(datetime.date.today())
        expected_date.grid(row=6, column=1, sticky="ew", pady=5)

        tk.Label(form_frame, text="Order Date:").grid(row=7, column=0, sticky="w")
        order_date = DateEntry(form_frame, width=18, background="darkblue", foreground="white", borderwidth=2,
                               date_pattern='yyyy-mm-dd')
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

    def show_main_menu(self):
        self.clear_frame()

        tk.Label(self.container, text=f"👋 Welcome, {self.username} ({self.role})",
                 font=("Arial", 14), bg="#f0f0f0", anchor="w").pack(anchor="w", padx=10)

        title = tk.Label(self.container, text="🏥 Company Management System", font=("Arial", 20, "bold"), bg="#f0f0f0")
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
            "1001": ["Monitoring Dashboard", "HR Department", "Management", "Product Management",
                     "Finance and Accounting", "Purchasing", "Inventory", "General Affairs", "Organization Chart",
                     "Reporting Tools", "Database Settings", "User Dashboard", "Create Order", "Order History"],
            "1011": ["Finance and Accounting", "Reporting Tools"],
            "1010": ["HR Department", "Reporting Tools"],
            "1013": ["Purchasing", "Reporting Tools"],
            "1012": ["General Affairs", "Reporting Tools"],
            "1002": ["Inventory"],
            "1008": ["Monitoring Dashboard", "Inventory", "Organization Chart"],
            "1009": ["Monitoring Dashboard", "Inventory", "Organization Chart"],
            "1003": ["Monitoring Dashboard", "Inventory", "Organization Chart", "Management"],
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

            btn_frame = tk.Frame(cell, width=180, height=130, bg="#ffffff", highlightbackground="#ccc",
                                 highlightthickness=1)
            btn_frame.pack_propagate(False)
            btn_frame.pack()

            icon = tk.Label(btn_frame, text=department_icons.get(department, ""), font=("Arial", 30), bg="#ffffff")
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
        elif department == "Product Management":
            self.show_product_management_tabs()
        elif department == "Finance and Accounting":
            self.show_finance_tabs()
        elif department == "Purchasing":
            self.show_purchasing_tabs()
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
        elif department == "Order History":
            self.show_order_history()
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
            tk.Label(self.container, text="🟢 Database Connected", fg="green", font=("Arial", 12, "bold"),
                     bg="#f0f0f0").pack()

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
        tk.Label(form, text="Username", font=("Arial", 12), bg="#f0f0f0").grid(row=2, column=0, sticky="e", padx=10,
                                                                               pady=5)
        self.db_user_entry = tk.Entry(form, font=("Arial", 12))
        self.db_user_entry.insert(0, self.db_user)
        self.db_user_entry.grid(row=2, column=1, padx=10, pady=5)

        # Password
        tk.Label(form, text="Password", font=("Arial", 12), bg="#f0f0f0").grid(row=3, column=0, sticky="e", padx=10,
                                                                               pady=5)
        self.db_pass_entry = tk.Entry(form, font=("Arial", 12), show="*")
        self.db_pass_entry.insert(0, self.db_pass)
        self.db_pass_entry.grid(row=3, column=1, padx=10, pady=5)

        # Database Name
        tk.Label(form, text="Database Name", font=("Arial", 12), bg="#f0f0f0").grid(row=4, column=0, sticky="e",
                                                                                    padx=10, pady=5)
        self.db_name_entry = tk.Entry(form, font=("Arial", 12))
        self.db_name_entry.insert(0, self.db_name)
        self.db_name_entry.grid(row=4, column=1, padx=10, pady=5)

        # Connect Button
        connect_btn = tk.Button(form, text="Connect", bg="#28a745", fg="white", font=("Arial", 12, "bold"),
                                command=self.connect_to_database)
        connect_btn.grid(row=5, columnspan=2, pady=20)

        back_button = tk.Button(self.container, text="⬅ Back to Main Menu", bg="#ff6b6b", fg="white",
                                font=("Arial", 12), command=self.show_main_menu)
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
