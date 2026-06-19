import customtkinter as ctk
import tkinter as tk
from tkinter import ttk
import tkinter.messagebox as messagebox
from datetime import datetime

# ==================== ALL BACKEND IMPORTS ====================
from main import con, cursor 

from Department import insert_department, show_department, update_department, delete_department
from Doctor import insert_doctor, show_doctor, update_doctor, delete_doctor
from Patient import insert_patient, show_patient, update_patient, delete_patient
from Appointment import insert_appointment, show_appointment, update_appointment, delete_appointment
from Diagnosis import insert_diagnosis, show_diagnosis, update_diagnosis, delete_diagnosis
from Medicine import insert_medicine, show_medicine, update_medicine, delete_medicine
from Nurse import insert_nurse, show_nurse, update_nurse, delete_nurse
from Payment import insert_payment, show_payment, update_payment, delete_payment
from Emergency_Case import insert_emergency_case, show_emergency_case, update_emergency_case, delete_emergency_case
from Admittee import insert_admittee, show_admittee, update_admittee, delete_admittee

# Theme Settings
ctk.set_appearance_mode("Light")
ctk.set_default_color_theme("blue")

class HospitalDashboard(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("ELIXORA CARE - Premium Multispeciality Hospital Management")
        self.geometry("1300x800")
        
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.create_login_page()

    # ==================== LOGIN PAGE ====================
    def create_login_page(self):
        self.login_frame = ctk.CTkFrame(self, fg_color="#0f172a") 
        self.login_frame.place(relwidth=1, relheight=1)

        card = ctk.CTkFrame(self.login_frame, width=400, height=500, fg_color="white", corner_radius=15)
        card.place(relx=0.5, rely=0.5, anchor="center")
        card.pack_propagate(False)

        ctk.CTkLabel(card, text="🏥", font=ctk.CTkFont(size=50)).pack(pady=(40, 10))
        ctk.CTkLabel(card, text="ELIXORA CARE", font=ctk.CTkFont(size=26, weight="bold"), text_color="#1e293b").pack()
        ctk.CTkLabel(card, text="Authorized Personnel Only", font=ctk.CTkFont(size=12), text_color="gray").pack(pady=(0, 30))

        self.user_entry = ctk.CTkEntry(card, width=280, height=45, placeholder_text="Username", font=ctk.CTkFont(size=14), fg_color="#f8fafc", text_color="black", border_color="#cbd5e1")
        self.user_entry.pack(pady=10)

        self.pass_entry = ctk.CTkEntry(card, width=280, height=45, placeholder_text="Password", show="*", font=ctk.CTkFont(size=14), fg_color="#f8fafc", text_color="black", border_color="#cbd5e1")
        self.pass_entry.pack(pady=10)

        def verify_login(event=None):
            username = self.user_entry.get()
            password = self.pass_entry.get()
            if username == "admin" and password == "admin@123":
                self.login_frame.destroy() 
                self.build_main_app()      
            else:
                messagebox.showerror("Access Denied", "Invalid Username or Password!")
                self.pass_entry.delete(0, 'end')

        login_btn = ctk.CTkButton(card, text="LOGIN", width=280, height=45, fg_color="#3b82f6", hover_color="#2563eb", font=ctk.CTkFont(size=15, weight="bold"), command=verify_login)
        login_btn.pack(pady=30)
        self.bind('<Return>', verify_login)


    # ==================== MAIN APP SETUP ====================
    def build_main_app(self):
        self.unbind('<Return>')

        self.sidebar_frame = ctk.CTkScrollableFrame(self, width=260, corner_radius=0, fg_color="#1a233a")
        self.sidebar_frame.grid(row=0, column=0, sticky="nsew")

        ctk.CTkLabel(self.sidebar_frame, text="🏥 ELIXORA CARE", font=ctk.CTkFont(size=22, weight="bold"), text_color="#4da8da").pack(padx=20, pady=(20, 5), anchor="w")
        ctk.CTkLabel(self.sidebar_frame, text="Luxury & Premium Healthcare", font=ctk.CTkFont(size=10), text_color="gray").pack(padx=20, pady=(0, 20), anchor="w")
        
        current_time = datetime.now().strftime("%Y-%m-%d  |  %H:%M")
        ctk.CTkButton(self.sidebar_frame, text=current_time, fg_color="#0f172a", hover=False, border_width=1, border_color="#2dd4bf", text_color="#2dd4bf").pack(padx=20, pady=10, fill="x")

        ctk.CTkLabel(self.sidebar_frame, text="CORE DASHBOARD", font=ctk.CTkFont(size=11, weight="bold"), text_color="gray").pack(padx=20, pady=(10, 5), anchor="w")
        ctk.CTkButton(self.sidebar_frame, text="Dashboard Home", fg_color="#2563eb", anchor="w", command=self.load_home_page).pack(padx=20, pady=5, fill="x")
        self.btn_sql = ctk.CTkButton(self.sidebar_frame, text="Live SQL Viewer", fg_color="#10b981", anchor="w", text_color="white", command=self.load_live_sql_page)
        self.btn_sql.pack(padx=20, pady=5, fill="x")

        ctk.CTkLabel(self.sidebar_frame, text="MANAGEMENT MODULES", font=ctk.CTkFont(size=11, weight="bold"), text_color="gray").pack(padx=20, pady=(20, 5), anchor="w")

        modules = [
            ("Department Setup", self.load_department_page),
            ("Doctor Roster", self.load_doctor_page),
            ("Patient Files", self.load_patient_page),
            ("Appointments", self.load_appointment_page),
            ("Diagnosis Logs", self.load_diagnosis_page),
            ("Drug Inventory", self.load_medicine_page),
            ("Nurse Duty Pool", self.load_nurse_page),
            ("Accounts & Billing", self.load_payment_page),
            ("Emergency Trauma", self.load_emergency_page),
            ("Admittee Directory", self.load_admittee_page)
        ]

        for text, cmd in modules:
            ctk.CTkButton(self.sidebar_frame, text=text, fg_color="#2b354f", hover_color="#3b4768", anchor="w", command=cmd).pack(padx=20, pady=3, fill="x")

        ctk.CTkLabel(self.sidebar_frame, text="").pack(expand=True, fill="both")

        self.btn_logout = ctk.CTkButton(self.sidebar_frame, text="🚪 Logout / Exit", fg_color="#ef4444", hover_color="#dc2626", anchor="w", command=self.logout_app)
        self.btn_logout.pack(padx=20, pady=(20, 20), fill="x", side="bottom")

        self.main_container = ctk.CTkFrame(self, fg_color="#f8fafc")
        self.main_container.grid(row=0, column=1, sticky="nsew", padx=10, pady=10)
        self.main_container.grid_rowconfigure(0, weight=1)
        self.main_container.grid_columnconfigure(0, weight=1)

        self.load_home_page()

    def clear_main_container(self):
        for widget in self.main_container.winfo_children():
            widget.destroy()

    def logout_app(self):
        ask = messagebox.askyesno("Confirm Logout", "Are you sure you want to log out?")
        if ask:
            self.sidebar_frame.grid_forget()
            self.main_container.grid_forget()
            self.create_login_page() 

    # ==================== 1. HOME PAGE ====================
    def load_home_page(self):
        self.clear_main_container()
        home_frame = ctk.CTkScrollableFrame(self.main_container, fg_color="transparent")
        home_frame.pack(fill="both", expand=True)

        header_frame = ctk.CTkFrame(home_frame, fg_color="transparent")
        header_frame.grid(row=0, column=0, columnspan=4, sticky="ew", padx=10)
        header_frame.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(header_frame, text="Welcome To, \"ELIXORA CARE\"\nOperational Excellence at a Glance", font=ctk.CTkFont(size=24, weight="bold"), justify="left", text_color="black").grid(row=0, column=0, pady=(10, 20), sticky="w")
        ctk.CTkButton(header_frame, text="◎ Open Live SQL Inspector", fg_color="#10b981", hover_color="#059669", command=self.load_live_sql_page).grid(row=0, column=1, pady=(10, 20), sticky="e")

        stats = ctk.CTkFrame(home_frame, fg_color="transparent")
        stats.grid(row=1, column=0, columnspan=4, padx=10, pady=10, sticky="ew")
        self.create_stat_card(stats, "Total Patients", "1,248", "#3b82f6", 0)
        self.create_stat_card(stats, "Active Doctors", "58", "#10b981", 1)
        self.create_stat_card(stats, "Appointments", "128", "#8b5cf6", 2)
        self.create_stat_card(stats, "IPD Bed Occupancy", "85%", "#f59e0b", 3)
        self.create_stat_card(stats, "Today's Revenue", "₹ 2,45,680", "#ef4444", 4)

        charts_frame = ctk.CTkFrame(home_frame, fg_color="transparent")
        charts_frame.grid(row=2, column=0, columnspan=4, padx=10, pady=20, sticky="ew")
        charts_frame.grid_columnconfigure((0, 1), weight=1)

        chart1 = ctk.CTkFrame(charts_frame, height=250, fg_color="white", corner_radius=10)
        chart1.grid(row=0, column=0, padx=(0, 10), sticky="nsew")
        ctk.CTkLabel(chart1, text="Patient Admission Logs Trend", font=ctk.CTkFont(weight="bold"), text_color="gray").pack(pady=(10,0))
        c1 = tk.Canvas(chart1, bg="white", height=180, highlightthickness=0)
        c1.pack(fill="both", expand=True, padx=20, pady=10)
        points = [(20, 150), (80, 100), (140, 120), (200, 50), (260, 90), (320, 30), (380, 110)]
        c1.create_line(points, fill="#3b82f6", width=3, smooth=True)
        for p in points: c1.create_oval(p[0]-4, p[1]-4, p[0]+4, p[1]+4, fill="#3b82f6", outline="white", width=2)
        for i in range(4): c1.create_line(20, i*45+15, 380, i*45+15, fill="#e2e8f0", dash=(4,4))

        chart2 = ctk.CTkFrame(charts_frame, height=250, fg_color="white", corner_radius=10)
        chart2.grid(row=0, column=1, padx=(10, 0), sticky="nsew")
        ctk.CTkLabel(chart2, text="Department Operational Revenue Share", font=ctk.CTkFont(weight="bold"), text_color="gray").pack(pady=(10,0))
        c2 = tk.Canvas(chart2, bg="white", height=180, highlightthickness=0)
        c2.pack(fill="both", expand=True, padx=20, pady=10)
        bar_data = [("OPD", 80), ("IPD", 140), ("Lab", 60), ("Pharma", 110), ("ER", 40)]
        for i, (label, height) in enumerate(bar_data):
            x0 = 40 + (i * 60); y0 = 170; x1 = x0 + 30; y1 = 170 - height
            c2.create_rectangle(x0, y0, x1, y1, fill="#10b981", outline="")
            c2.create_text(x0+15, y0+10, text=label, fill="gray", font=("Arial", 9))
        for i in range(4): c2.create_line(20, i*40+10, 350, i*40+10, fill="#e2e8f0", dash=(4,4))

        ctk.CTkLabel(home_frame, text="Quick Management Modules Orchestrator", font=ctk.CTkFont(size=18, weight="bold"), text_color="black").grid(row=3, column=0, columnspan=4, padx=20, pady=(20, 10), sticky="w")
        
        quick_frame = ctk.CTkFrame(home_frame, fg_color="transparent")
        quick_frame.grid(row=4, column=0, columnspan=4, padx=10, sticky="ew")
        quick_frame.grid_columnconfigure((0,1,2,3), weight=1, uniform="col")

        ctk.CTkButton(quick_frame, text="🏢 Department Setup Desk", command=self.load_department_page, fg_color="#8b5cf6", hover_color="#7c3aed", height=60, corner_radius=8).grid(row=0, column=0, padx=10, pady=10, sticky="ew")
        ctk.CTkButton(quick_frame, text="👨‍⚕️ Professional Doctor Roster", command=self.load_doctor_page, fg_color="#3b82f6", hover_color="#2563eb", height=60, corner_radius=8).grid(row=0, column=1, padx=10, pady=10, sticky="ew")
        ctk.CTkButton(quick_frame, text="🛏️ Central Patient Files", command=self.load_patient_page, fg_color="#10b981", hover_color="#059669", height=60, corner_radius=8).grid(row=0, column=2, padx=10, pady=10, sticky="ew")
        ctk.CTkButton(quick_frame, text="📅 Appointment Scheduler", command=self.load_appointment_page, fg_color="#f59e0b", hover_color="#d97706", height=60, corner_radius=8).grid(row=0, column=3, padx=10, pady=10, sticky="ew")

        ctk.CTkButton(quick_frame, text="🔬 Medical Diagnosis Logs", command=self.load_diagnosis_page, fg_color="#ec4899", hover_color="#db2777", height=60, corner_radius=8).grid(row=1, column=0, padx=10, pady=10, sticky="ew")
        ctk.CTkButton(quick_frame, text="💊 Pharmacy Drug Inventory", command=self.load_medicine_page, fg_color="#ef4444", hover_color="#dc2626", height=60, corner_radius=8).grid(row=1, column=1, padx=10, pady=10, sticky="ew")
        ctk.CTkButton(quick_frame, text="👩‍⚕️ Nurse Duty Pool Ledger", command=self.load_nurse_page, fg_color="#06b6d4", hover_color="#0891b2", height=60, corner_radius=8).grid(row=1, column=2, padx=10, pady=10, sticky="ew")
        ctk.CTkButton(quick_frame, text="💳 Accounts Ledger & Billing", command=self.load_payment_page, fg_color="#14b8a6", hover_color="#0d9488", height=60, corner_radius=8).grid(row=1, column=3, padx=10, pady=10, sticky="ew")

        ctk.CTkButton(quick_frame, text="🚑 Emergency Trauma Ward", command=self.load_emergency_page, fg_color="#f97316", hover_color="#ea580c", height=60, corner_radius=8).grid(row=2, column=0, padx=10, pady=10, sticky="ew")
        ctk.CTkButton(quick_frame, text="📋 Admittee Directory (IPD)", command=self.load_admittee_page, fg_color="#6366f1", hover_color="#4f46e5", height=60, corner_radius=8).grid(row=2, column=1, padx=10, pady=10, sticky="ew")

    def create_stat_card(self, parent, title, value, color, col):
        card = ctk.CTkFrame(parent, fg_color="white", corner_radius=10)
        card.grid(row=0, column=col, padx=10, pady=10, sticky="ew")
        parent.grid_columnconfigure(col, weight=1)
        ctk.CTkFrame(card, width=4, height=40, fg_color=color).grid(row=0, column=0, rowspan=2, padx=(10, 5), pady=15)
        ctk.CTkLabel(card, text=title, font=ctk.CTkFont(size=12, weight="bold"), text_color="gray").grid(row=0, column=1, sticky="w", pady=(15, 0))
        ctk.CTkLabel(card, text=value, font=ctk.CTkFont(size=18, weight="bold"), text_color="black").grid(row=1, column=1, sticky="w", pady=(0, 15))


    # ==================== LIVE SQL VIEWER PAGE ====================
    def load_live_sql_page(self):
        self.clear_main_container()
        frame = ctk.CTkFrame(self.main_container, fg_color="transparent")
        frame.pack(fill="both", expand=True)

        ctk.CTkLabel(frame, text="👁️ SQL Structural Live Query Inspector", font=ctk.CTkFont(size=24, weight="bold"), text_color="#1e293b").pack(anchor="w", padx=30, pady=(30, 20))
        
        control_card = ctk.CTkFrame(frame, fg_color="white", corner_radius=10, border_width=1, border_color="#e2e8f0")
        control_card.pack(fill="x", padx=30, pady=10)

        inner_frame = ctk.CTkFrame(control_card, fg_color="transparent")
        inner_frame.pack(padx=20, pady=15, anchor="w", fill="x")

        ctk.CTkLabel(inner_frame, text="Target SQL Entity Registry Table:", text_color="black", font=ctk.CTkFont(weight="bold")).grid(row=0, column=0, padx=(0, 10))
        
        tables = ["department", "doctor", "patient", "appointment", "diagnosis", "medicine", "nurse", "payment", "emergency_case", "admittee"]
        
        query_label = ctk.CTkLabel(inner_frame, text="", text_color="#10b981", font=ctk.CTkFont(weight="bold", slant="italic", size=14))
        query_label.grid(row=0, column=3, padx=20)

        table_card = ctk.CTkFrame(frame, fg_color="white", corner_radius=10, border_width=1, border_color="#e2e8f0")
        table_card.pack(fill="both", expand=True, padx=30, pady=(10, 20))

        tree_scroll_y = tk.Scrollbar(table_card)
        tree_scroll_y.pack(side="right", fill="y")
        tree_scroll_x = tk.Scrollbar(table_card, orient='horizontal')
        tree_scroll_x.pack(side="bottom", fill="x")

        style = ttk.Style()
        style.theme_use("default")
        style.configure("Treeview", background="#f8fafc", foreground="black", rowheight=25, fieldbackground="#f8fafc")
        style.configure("Treeview.Heading", font=('Arial', 10, 'bold'), background="#e2e8f0", foreground="black")
        style.map('Treeview', background=[('selected', '#3b82f6')])

        tree = ttk.Treeview(table_card, yscrollcommand=tree_scroll_y.set, xscrollcommand=tree_scroll_x.set)
        tree.pack(fill="both", expand=True, padx=10, pady=10)
        tree_scroll_y.config(command=tree.yview)
        tree_scroll_x.config(command=tree.xview)

        def sync_logs(*args):
            selected_table = combo_table.get()
            query_label.configure(text=f"Executing SQL: SELECT * FROM {selected_table};")
            tree.delete(*tree.get_children())
            try:
                cursor.execute(f"SELECT * FROM {selected_table}")
                rows = cursor.fetchall()
                if cursor.description:
                    columns = [desc[0].upper() for desc in cursor.description]
                    tree["columns"] = columns
                    tree["show"] = "headings"
                    for col in columns:
                        tree.heading(col, text=col)
                        tree.column(col, width=120, anchor="center")
                    for row in rows:
                        tree.insert("", "end", values=row)
                else:
                    messagebox.showinfo("Info", "Table is empty.")
            except Exception as e:
                messagebox.showerror("SQL Error", f"Failed to fetch data:\n\n{e}")

        combo_table = ctk.CTkComboBox(inner_frame, values=tables, width=200, fg_color="#f8fafc", text_color="black", border_color="#cbd5e1", button_color="#94a3b8", command=sync_logs)
        combo_table.grid(row=0, column=1, padx=10)
        combo_table.set("payment")

        ctk.CTkButton(inner_frame, text="🔄 Synchronize Logs", command=sync_logs, fg_color="#3b82f6", hover_color="#2563eb", font=ctk.CTkFont(weight="bold")).grid(row=0, column=2, padx=20)

        btn_frame = ctk.CTkFrame(frame, fg_color="transparent")
        btn_frame.pack(fill="x", padx=30, pady=(0, 20))
        ctk.CTkButton(btn_frame, text="↩ Return to Main Console", command=self.load_home_page, fg_color="#64748b", hover_color="#475569", font=ctk.CTkFont(weight="bold")).pack(side="left")

        sync_logs()


    # ==================== GENERIC CRUD FORM BUILDER (ADVANCED WITH AUTO-FILL & FK) ====================
    def build_form(self, title, emoji, fields, insert_func, update_func, delete_func, show_func, target_idx, reload_page_func):
        self.clear_main_container()
        frame = ctk.CTkScrollableFrame(self.main_container, fg_color="transparent")
        frame.pack(fill="both", expand=True)

        ctk.CTkLabel(frame, text=f"{emoji} {title}", font=ctk.CTkFont(size=22, weight="bold"), text_color="black").pack(anchor="w", padx=30, pady=(30, 20))
        card = ctk.CTkFrame(frame, fg_color="white", corner_radius=10)
        card.pack(fill="x", padx=30, pady=10)

        inp_frame = ctk.CTkFrame(card, fg_color="transparent")
        inp_frame.pack(fill="x", padx=20, pady=20)

        # 🚀 Fetch Data dynamically for the target dropdown
        target_options = ["-- Select Target --"]
        try:
            records = show_func()
            if records:
                options = [str(row[target_idx]) for row in records]
                target_options.extend(list(dict.fromkeys(options))) 
        except Exception as e:
            print("DB Fetch Error:", e)

        # 📝 CREATE DATA ENTRY FIELDS (Normal Entries + Foreign Key Dropdowns)
        entries = []
        for i, field in enumerate(fields):
            row_num = (i // 2) + 2  
            col_num = (i % 2) * 2
            
            label_text = field[0]
            field_type = field[1]

            ctk.CTkLabel(inp_frame, text=label_text, text_color="black").grid(row=row_num, column=col_num, padx=10, pady=10, sticky="w")
            
            if field_type == "entry":
                ent = ctk.CTkEntry(inp_frame, width=220, fg_color="#f8fafc", text_color="black")
                ent.grid(row=row_num, column=col_num+1, padx=10, pady=10)
                entries.append(ent)
                
            elif field_type == "fk":
                # Foreign Key Dropdown Setup!
                fetch_func = field[2]
                display_idx = field[3]
                options = ["-- Select --"]
                try:
                    recs = fetch_func()
                    if recs:
                        # Format will be "ID - Name" so we can extract ID easily
                        options.extend([f"{r[0]} - {r[display_idx]}" for r in recs])
                except: pass
                
                ent = ctk.CTkComboBox(inp_frame, values=options, width=220, fg_color="#f8fafc", text_color="black", button_color="#94a3b8")
                ent.grid(row=row_num, column=col_num+1, padx=10, pady=10)
                ent.set("-- Select --")
                entries.append(ent)

        btn_frame = ctk.CTkFrame(frame, fg_color="transparent")
        btn_frame.pack(fill="x", padx=30, pady=20)

        # 🎯 TARGET SELECTION AUTO-FILL LOGIC
        def on_target_select(choice):
            # First, clear everything
            for w in entries:
                if isinstance(w, ctk.CTkComboBox): w.set("-- Select --")
                else: w.delete(0, 'end')

            if choice == "-- Select Target --": return

            try:
                records = show_func()
                for row in records:
                    if str(row[target_idx]) == choice:
                        # We found the record! Auto-fill it.
                        for i, w in enumerate(entries):
                            if i + 1 < len(row):  # ID is row[0], data is row[1:]
                                val = str(row[i + 1])
                                
                                # If it's a Foreign Key combobox, find the exact option
                                if fields[i][1] == "fk":
                                    prefix = f"{val} -"
                                    for opt in w.cget("values"):
                                        if opt.startswith(prefix):
                                            w.set(opt)
                                            break
                                else:
                                    w.insert(0, val)
                        break
            except Exception as e:
                print("Error Auto-filling:", e)

        # Place target dropdown after defining on_target_select
        ctk.CTkLabel(inp_frame, text="Select Target (Update/Delete):", text_color="#1d4ed8", font=ctk.CTkFont(weight="bold")).grid(row=0, column=0, padx=10, pady=(10, 20), sticky="w")
        target_entry = ctk.CTkComboBox(inp_frame, values=target_options, width=250, border_color="#cbd5e1", fg_color="#ffffff", text_color="black", button_color="#94a3b8", command=on_target_select)
        target_entry.grid(row=0, column=1, columnspan=3, padx=10, pady=(10, 20), sticky="w")
        target_entry.set("-- Select Target --")
        ctk.CTkFrame(inp_frame, height=2, fg_color="#e2e8f0").grid(row=1, column=0, columnspan=4, sticky="ew", pady=(0, 20))

        # --- DATA EXTRACTION LOGIC ---
        def extract_values():
            vals = []
            for i, w in enumerate(entries):
                val = w.get()
                # If it's an FK like "1 - Cardiology", extract the '1'
                if fields[i][1] == "fk" and " - " in val:
                    val = val.split(" - ")[0]
                elif val == "-- Select --":
                    val = ""
                vals.append(val)
            return vals

        # --- BUTTON ACTIONS ---
        def on_insert():
            values = extract_values()
            if "" in values:
                messagebox.showwarning("Warning", "Please fill all fields to save!")
                return
            try:
                insert_func(*values)
                messagebox.showinfo("Success", f"{title} Record Inserted Successfully!")
                reload_page_func() 
            except Exception as e:
                messagebox.showerror("Error", f"Failed to Insert:\n\n{e}")

        def on_update():
            target = target_entry.get()
            values = extract_values()
            if target == "-- Select Target --":
                messagebox.showwarning("Warning", "Please select a target!")
                return
            try:
                update_func(target, *values)
                messagebox.showinfo("Success", f"{title} Record Updated Successfully!")
                reload_page_func()
            except Exception as e:
                messagebox.showerror("Error", f"Failed to Update:\n\n{e}")

        def on_delete():
            target = target_entry.get()
            if target == "-- Select Target --":
                messagebox.showwarning("Warning", "Please select a target!")
                return
            confirm = messagebox.askyesno("Confirm", f"Delete record for '{target}'?")
            if confirm:
                try:
                    delete_func(target)
                    messagebox.showinfo("Success", "Record Deleted!")
                    reload_page_func()
                except Exception as e:
                    messagebox.showerror("Error", f"Failed to Delete:\n\n{e}")

        ctk.CTkButton(btn_frame, text="💾 Save Record", fg_color="#10b981", hover_color="#059669", font=ctk.CTkFont(weight="bold"), command=on_insert).pack(side="left", padx=(0, 10))
        ctk.CTkButton(btn_frame, text="🔄 Update Record", fg_color="#3b82f6", hover_color="#2563eb", font=ctk.CTkFont(weight="bold"), command=on_update).pack(side="left", padx=10)
        ctk.CTkButton(btn_frame, text="🗑️ Delete Record", fg_color="#ef4444", hover_color="#dc2626", font=ctk.CTkFont(weight="bold"), command=on_delete).pack(side="left", padx=10)
        ctk.CTkButton(btn_frame, text="↩ Dashboard", fg_color="#64748b", hover_color="#475569", font=ctk.CTkFont(weight="bold"), command=self.load_home_page).pack(side="right")


    # ==================== PAGE CONFIGURATIONS ====================
    # Format: ("Label Name", "type", show_function (if FK), index_to_display (if FK))

    def load_department_page(self):
        fields = [
            ("Department Name:", "entry"), 
            ("Floor Location:", "entry")
        ]
        self.build_form("Department Setup Desk", "🏢", fields, insert_department, update_department, delete_department, show_department, 1, self.load_department_page)

    def load_doctor_page(self):
        fields = [
            ("Doctor Name:", "entry"), 
            ("Specialization:", "entry"), 
            ("Phone No:", "entry"), 
            ("Salary:", "entry"), 
            ("Department:", "fk", show_department, 1)  # Index 1 = Department Name
        ]
        self.build_form("Professional Doctor Roster", "👨‍⚕️", fields, insert_doctor, update_doctor, delete_doctor, show_doctor, 1, self.load_doctor_page)

    def load_patient_page(self):
        fields = [
            ("Patient Name:", "entry"), 
            ("Gender:", "entry"), 
            ("DOB (YYYY-MM-DD):", "entry"), 
            ("Phone No:", "entry"), 
            ("Address:", "entry"), 
            ("Blood Group:", "entry"), 
            ("Department:", "fk", show_department, 1),
            ("Doctor:", "fk", show_doctor, 1)
        ]
        self.build_form("Central Patient Files", "🛏️", fields, insert_patient, update_patient, delete_patient, show_patient, 1, self.load_patient_page)

    def load_appointment_page(self):
        fields = [
            ("Appt Date (YYYY-MM-DD):", "entry"), 
            ("Time (HH:MM:SS):", "entry"), 
            ("Patient:", "fk", show_patient, 1), 
            ("Doctor:", "fk", show_doctor, 1)
        ]
        self.build_form("Appointment Scheduler", "📅", fields, insert_appointment, update_appointment, delete_appointment, show_appointment, 1, self.load_appointment_page)

    def load_diagnosis_page(self):
        fields = [
            ("Diagnosis Name:", "entry"), 
            ("Time (HH:MM):", "entry"), 
            ("Remark:", "entry"), 
            ("Patient:", "fk", show_patient, 1), 
            ("Doctor:", "fk", show_doctor, 1)
        ]
        self.build_form("Medical Diagnosis Logs", "🔬", fields, insert_diagnosis, update_diagnosis, delete_diagnosis, show_diagnosis, 1, self.load_diagnosis_page)

    def load_medicine_page(self):
        fields = [
            ("Medicine Name:", "entry"), 
            ("Company Name:", "entry"), 
            ("Price:", "entry"), 
            ("Stock:", "entry"), 
            ("Diagnosis:", "fk", show_diagnosis, 1)
        ]
        self.build_form("Pharmacy Drug Inventory", "💊", fields, insert_medicine, update_medicine, delete_medicine, show_medicine, 1, self.load_medicine_page)

    def load_nurse_page(self):
        fields = [
            ("Nurse Name:", "entry"), 
            ("Phone No:", "entry"), 
            ("Salary:", "entry"), 
            ("Department:", "fk", show_department, 1)
        ]
        self.build_form("Nurse Duty Pool Ledger", "👩‍⚕️", fields, insert_nurse, update_nurse, delete_nurse, show_nurse, 1, self.load_nurse_page)

    def load_payment_page(self):
        fields = [
            ("Amount:", "entry"), 
            ("Payment Method:", "entry"), 
            ("Payment Date:", "entry"), 
            ("Patient:", "fk", show_patient, 1), 
            ("Diagnosis:", "fk", show_diagnosis, 1)
        ]
        self.build_form("Accounts Ledger & Billing", "💳", fields, insert_payment, update_payment, delete_payment, show_payment, 3, self.load_payment_page)

    def load_emergency_page(self):
        fields = [
            ("Date (YYYY-MM-DD):", "entry"), 
            ("Emergency Type:", "entry"), 
            ("BP Level:", "entry"), 
            ("Patient:", "fk", show_patient, 1), 
            ("Doctor:", "fk", show_doctor, 1)
        ]
        self.build_form("Emergency Trauma Ward", "🚑", fields, insert_emergency_case, update_emergency_case, delete_emergency_case, show_emergency_case, 1, self.load_emergency_page)

    def load_admittee_page(self):
        fields = [
            ("Admittee Date:", "entry"), 
            ("Discharge Date:", "entry"), 
            ("Patient:", "fk", show_patient, 1), 
            ("Doctor:", "fk", show_doctor, 1)
        ]
        self.build_form("Admittee Directory (IPD)", "📋", fields, insert_admittee, update_admittee, delete_admittee, show_admittee, 1, self.load_admittee_page)


if __name__ == "__main__":
    app = HospitalDashboard()
    app.mainloop()