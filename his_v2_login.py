import tkinter as tk
from tkinter import messagebox

department_icons = {
    "Monitoring Dashboard": "📊",
    "HR Department": "👥",
    "Management": "🏢",
    "Purchasing": "🛒",
    "Inventory": "📦",
    "General Affairs": "📋",
    "Patients Data": "🧑‍⚕️",
    "Doctors & Staff Data": "👨‍⚕️"
}

class HospitalManagementSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Hospital Management System")
        self.root.configure(bg="#f0f0f0")
        self.root.minsize(1620, 800)

        self.username = None
        self.role = None

        self.container = tk.Frame(root, bg="#f0f0f0", padx=10, pady=10)
        self.container.pack(fill="both", expand=True)

        self.show_login_page()

    def clear_frame(self):
        for widget in self.container.winfo_children():
            widget.destroy()

    def show_login_page(self):
        self.clear_frame()

        login_frame = tk.Frame(self.container, bg="#f0f0f0")
        login_frame.place(relx=0.5, rely=0.4, anchor="center")

        tk.Label(login_frame, text="Login Hospital Management System", font=("Arial", 24, "bold"), bg="#f0f0f0").pack(pady=(0, 20))

        tk.Label(login_frame, text="Username", font=("Arial", 12), bg="#f0f0f0").pack()
        self.username_entry = tk.Entry(login_frame, font=("Arial", 12))
        self.username_entry.pack(pady=5)

        tk.Label(login_frame, text="Password", font=("Arial", 12), bg="#f0f0f0").pack()
        self.password_entry = tk.Entry(login_frame, font=("Arial", 12), show="*")
        self.password_entry.pack(pady=5)

        login_btn = tk.Button(login_frame, text="Login", font=("Arial", 12), bg="#007acc", fg="white",
                              command=self.authenticate_user)
        login_btn.pack(pady=20)

    def authenticate_user(self):
        username = self.username_entry.get()
        password = self.password_entry.get()

        # Check credentials
        if username == "mamadmni" and password == "mamad21":
            self.username = username
            self.role = "Developer"
            self.show_main_menu()
        else:
            messagebox.showerror("Login Failed", "Invalid username or password.")

    def show_main_menu(self):
        self.clear_frame()

        welcome_text = f"👋 Welcome, {self.username} ({self.role})"
        welcome_label = tk.Label(self.container, text=welcome_text, font=("Arial", 14), bg="#f0f0f0", anchor="w")
        welcome_label.pack(anchor="w", pady=(0, 5), padx=10)

        title = tk.Label(self.container, text="🏥 Hospital Management System", font=("Arial", 20, "bold"), bg="#f0f0f0")
        title.pack(pady=(0, 20))

        # Scrollable canvas frame
        canvas = tk.Canvas(self.container, bg="#f0f0f0", highlightthickness=0)
        scrollbar = tk.Scrollbar(self.container, orient="horizontal", command=canvas.xview)
        scroll_frame = tk.Frame(canvas, bg="#f0f0f0")

        scroll_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas.create_window((0, 0), window=scroll_frame, anchor="nw")
        canvas.configure(xscrollcommand=scrollbar.set)

        canvas.pack(fill="both", expand=True)
        scrollbar.pack(fill="x")

        # Add buttons in one horizontal row
        for index, department in enumerate(department_icons):
            cell = tk.Frame(scroll_frame, bg="#f0f0f0", padx=10, pady=10)
            cell.grid(row=0, column=index)

            btn_frame = tk.Frame(cell, width=180, height=130, bg="#ffffff", highlightbackground="#ccc", highlightthickness=1)
            btn_frame.pack_propagate(False)
            btn_frame.pack()

            icon = tk.Label(btn_frame, text=department_icons[department], font=("Arial", 30), bg="#ffffff")
            icon.pack(pady=(10, 5))

            btn = tk.Button(
                btn_frame, text=department, wraplength=120, bg="#007acc", fg="white",
                font=("Arial", 10, "bold"),
                command=lambda d=department: self.show_department_page(d)
            )
            btn.pack(fill="both", expand=True, padx=10, pady=(0, 10))

    def show_department_page(self, department):
        self.clear_frame()

        welcome_text = f"👋 Welcome, {self.username} ({self.role})"
        tk.Label(self.container, text=welcome_text, font=("Arial", 14), bg="#f0f0f0", anchor="w").pack(anchor="w", pady=(0, 5), padx=10)

        label = tk.Label(self.container, text=department, font=("Arial", 22, "bold"), bg="#f0f0f0")
        label.pack(pady=(0, 20))

        content = tk.Label(self.container, text=f"Welcome to {department}", font=("Arial", 14), bg="#f0f0f0")
        content.pack(pady=(0, 20))

        back_button = tk.Button(
            self.container, text="⬅ Back to Main Menu", bg="#ff6b6b", fg="white",
            font=("Arial", 12), command=self.show_main_menu
        )
        back_button.pack()

if __name__ == "__main__":
    root = tk.Tk()
    app = HospitalManagementSystem(root)
    root.mainloop()
