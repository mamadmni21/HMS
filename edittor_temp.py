def show_management_tabs(self):
    from tkinter import ttk
    import tkinter as tk
    import mysql.connector
    from tkinter import messagebox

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
        "Profit Management": "📈 Analyze profitability metrics, margins, and financial efficiency insights."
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
                ("Estimated profit amount", "est_profit_amount"), ("Estimated profit percentage", "est_profit_percentage"),
                ("Actual progress ID", "actual_progress_id"), ("Revenue recognition ID", "rev_recognition_id"),
                ("Total cost incurred ID", "tot_cost_incurred_id"), ("Profit attributable ID", "profit_attributable_id"),
                ("Progress billing ID", "progress_billing_id"), ("Retention SUM ID", "retention_sum_id"),
                ("Total progress billing ID", "tot_progress_billing_id"), ("Work in progress ID", "work_in_progress_id"),
                ("Project status", "proj_sts"), ("Project created", "created_date")
            ]

            detail_vars = {}
            for idx, (label_text, col_name) in enumerate(labels):
                tk.Label(form_frame, text=label_text + ":", font=("Arial", 10, "bold"), bg="#ffffff").grid(row=idx, column=0, sticky="w", pady=2)
                var = tk.StringVar()
                tk.Label(form_frame, textvariable=var, font=("Arial", 10), bg="#ffffff").grid(row=idx, column=1, sticky="w", pady=2)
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

            tk.Button(right_frame, text="🖨️ Print PDF", font=("Arial", 11), bg="#4caf50", fg="white", command=print_pdf).pack(pady=10)
            load_projects()

        elif proj_tab_name == "Client Management":
            tk.Label(tab, text="👥 Client Management", font=("Arial", 16, "bold"), bg="#ffffff").pack(pady=(20, 5))
            tk.Label(tab, text="Search, view, and update client profiles and interactions.",
                     font=("Arial", 12), bg="#ffffff").pack(pady=5)

        elif proj_tab_name == "Profit Management":
            tk.Label(tab, text="📈 Profit Management", font=("Arial", 16, "bold"), bg="#ffffff").pack(pady=(20, 5))
            tk.Label(tab, text="Review profit margins, trends, and cost-efficiency analysis.",
                     font=("Arial", 12), bg="#ffffff").pack(pady=5)

        else:
            label = tk.Label(tab, text=placeholder_text, font=("Arial", 14), bg="#ffffff",
                             anchor="w", justify="left", wraplength=800)
            label.pack(pady=20, padx=20)
