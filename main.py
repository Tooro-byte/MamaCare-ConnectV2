import tkinter as tk
import json
from tkinter import ttk
from tkinter import messagebox
from datetime import datetime, date



try:
    with open("mothers.json", "r") as file:
     mothers = json.load(file)
except FileNotFoundError:   
    mothers = []

# =========================================================
# 1. CREATE THE MAIN APPLICATION WINDOW
# =========================================================

root = tk.Tk()
root.title("MamaCare Connect - Version 2.0")
root.geometry("900x600")

# =========================================================
# 2. CREATE THE MAIN APPLICATION FRAMES
# =========================================================

# Left sidebar
sidebar = tk.Frame(root, bg="#07564F", width=220)
sidebar.pack(fill="y", side="left")

# Main content workspace
main_content = tk.Frame(root, bg="#F2F6F5")
main_content.pack(fill="both", side="right", expand=True)


# =========================================================
# 3. CREATE THE APPLICATION TITLE
# =========================================================

app_title = tk.Label(
    sidebar,
    text="MamaCare",
    font=("Arial", 20, "bold"),
    bg="white",
    fg="#E83BC8"
)

app_title.pack(padx=28)


# =========================================================
# 4. FUNCTION TO CREATE SIDEBAR BUTTONS
# =========================================================

def create_sidebar_buttons(text, command):

    button = tk.Button(
        sidebar,
        text=text,
        font=("Arial", 12),
        fg="white",
        bg="#087F73",
        width=20,
        command=command
    )

    button.pack(pady=8)

    return button


# =========================================================
# 5. DASHBOARD SCREEN
# =========================================================

def show_dashboard():

    # Clear the previous screen
    for widget in main_content.winfo_children():
        widget.destroy()

    # =====================================================
    # 1. DASHBOARD HEADING
    # =====================================================

    dashboard_label = tk.Label(
        main_content,
        text="Welcome to MamaCare Connect Dashboard",
        font=("Arial", 20, "bold"),
        fg="#07564F",
        bg="#F2F6F5"
    )

    dashboard_label.pack(anchor="w", padx=25, pady=20)

    # =====================================================
    # 2. CALCULATE DASHBOARD STATISTICS
    # =====================================================

    total_mothers = len(mothers)

    total_appointments = sum(
        len(mother.get("appointments", []))
        for mother in mothers
    )

    upcoming_appointments = 0

    for mother in mothers:

        for appointment in mother.get("appointments", []):

            try:
                appointment_date = datetime.strptime(
                    appointment,
                    "%Y-%m-%d"
                ).date()

                if appointment_date >= date.today():
                    upcoming_appointments += 1

            except ValueError:
                continue

    # =====================================================
    # 3. CREATE STATISTICS FRAME
    # =====================================================

    statistics_frame = tk.Frame(
        main_content,
        bg="#F2F6F5"
    )

    statistics_frame.pack(fill="x", padx=20, pady=15)

    # =====================================================
    # 4. FUNCTION TO CREATE DASHBOARD CARDS
    # =====================================================

    def create_dashboard_card(parent, title, value, color):

        card = tk.Frame(
            parent,
            bg="white",
            width=190,
            height=110,
            highlightbackground=color,
            highlightthickness=2
        )

        card.pack(side="left", padx=8, expand=True, fill="both")

        card.pack_propagate(False)

        card_title = tk.Label(
            card,
            text=title,
            font=("Arial", 11, "bold"),
            fg="#555555",
            bg="white"
        )

        card_title.pack(pady=(15, 5))

        card_value = tk.Label(
            card,
            text=str(value),
            font=("Arial", 24, "bold"),
            fg=color,
            bg="white"
        )

        card_value.pack()

    # =====================================================
    # 5. DISPLAY DASHBOARD STATISTICS
    # =====================================================

    create_dashboard_card(
        statistics_frame,
        "Registered Mothers",
        total_mothers,
        "#087F73"
    )

    create_dashboard_card(
        statistics_frame,
        "Total Appointments",
        total_appointments,
        "#34204E"
    )

    create_dashboard_card(
        statistics_frame,
        "Upcoming Appointments",
        upcoming_appointments,
        "#D97706"
    )

    # =====================================================
    # 6. RECENTLY REGISTERED MOTHERS
    # =====================================================

    recent_frame = tk.LabelFrame(
        main_content,
        text="Recently Registered Mothers",
        font=("Arial", 12, "bold"),
        fg="#07564F",
        bg="#F2F6F5",
        padx=15,
        pady=10
    )

    recent_frame.pack(fill="both", expand=True, padx=25, pady=15)

    if mothers:

        # Display the five most recently registered mothers

        for mother in reversed(mothers[-5:]):

            mother_label = tk.Label(
                recent_frame,
                text=f"Mother: {mother.get('name', 'Unknown')}   |   "
                     f"Phone: {mother.get('phone', 'N/A')}",
                font=("Arial", 10),
                fg="#333333",
                bg="#F2F6F5",
                anchor="w"
            )

            mother_label.pack(fill="x", pady=5)

    else:

        no_records_label = tk.Label(
            recent_frame,
            text="No mothers have been registered yet.",
            font=("Arial", 11),
            fg="#777777",
            bg="#F2F6F5"
        )

        no_records_label.pack(pady=15)

    # =====================================================
    # 7. DASHBOARD QUICK ACTIONS
    # =====================================================

    quick_actions = tk.Frame(
        main_content,
        bg="#F2F6F5"
    )

    quick_actions.pack(pady=15)

    tk.Button(
        quick_actions,
        text="Register Mother",
        font=("Arial", 10, "bold"),
        fg="white",
        bg="#087F73",
        command=show_mother_registration
    ).pack(side="left", padx=8)

    tk.Button(
        quick_actions,
        text="View Maternal Records",
        font=("Arial", 10, "bold"),
        fg="white",
        bg="#34204E",
        command=show_maternal_record
    ).pack(side="left", padx=8)

    tk.Button(
        quick_actions,
        text="Appointments",
        font=("Arial", 10, "bold"),
        fg="white",
        bg="#087F73",
        command=show_appointments
    ).pack(side="left", padx=8)

# ===========================
# 6. MATERNAL RECORDS SCREEN 
# ===========================
def show_maternal_record():

    # Clear the previous screen
    for widget in main_content.winfo_children():
        widget.destroy()

    # Create the records heading
    maternal_record = tk.Label(
        main_content,
        text="MamaCare Official Maternal Records",
        bg="#936339",
        fg="white",
        font=("Arial", 16, "bold")
    )
    maternal_record.pack(fill="x", pady=8)
    # =====================================================
    # SEARCH SECTION
    # =====================================================

    # Create a frame to hold the search widgets
    search_frame = tk.Frame(main_content, bg="#F2F6F5")
    search_frame.pack(fill="x", padx=15, pady=10)

    # Search instruction label
    search_label = tk.Label(
        search_frame,
        text="Search Mother:",
        font=("Arial", 11, "bold"),
        bg="#F2F6F5",
        fg="#07564F"
    )

    search_label.pack(side="left", padx=5)

    # Search input field
    search_entry = tk.Entry(
        search_frame,
        font=("Arial", 11),
        width=35
    )

    search_entry.pack(side="left", padx=5)

    # Create a container for the table and scrollbar
    table_frame = tk.Frame(main_content, bg="#F2F6F5")
    table_frame.pack(fill="both", expand=True, padx=15, pady=10)

    # Define the table columns
    columns = (
        "name",
        "phone",
        "age",
        "pregnancy_month",
        "email"
    )

    # Create the Treeview table
    mother_table = ttk.Treeview(
        table_frame,
        columns=columns,
        show="headings",
        height=18
    )

    # Define the column headings
    mother_table.heading("name", text="Mother's Name")
    mother_table.heading("phone", text="Telephone")
    mother_table.heading("age", text="Age")
    mother_table.heading("pregnancy_month", text="Pregnancy Month")
    mother_table.heading("email", text="Email Address")

    # Define column widths and alignment
    mother_table.column("name", width=150, anchor="w")
    mother_table.column("phone", width=120, anchor="center")
    mother_table.column("age", width=60, anchor="center")
    mother_table.column("pregnancy_month", width=130, anchor="center")
    mother_table.column("email", width=180, anchor="w")

    # Create a vertical scrollbar
    scrollbar = ttk.Scrollbar(
        table_frame,
        orient="vertical",
        command=mother_table.yview
    )

    mother_table.configure(yscrollcommand=scrollbar.set)

    # Position the table and scrollbar
    mother_table.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    # =====================================================
    # FUNCTION TO DISPLAY MOTHER RECORDS
    # =====================================================

    def display_mothers(records):

        # Remove existing rows from the table
        for item in mother_table.get_children():
            mother_table.delete(item)

        # Insert the supplied mother records
        for mother in records:

            mother_table.insert(
                "",
                "end",
                values=(
                    mother.get("name", ""),
                    mother.get("phone", ""),
                    mother.get("age", ""),
                    mother.get("pregnancy_month", ""),
                    mother.get("email", "")
                )
            )

    # =====================================================
    # SEARCH FUNCTION
    # =====================================================

    def search_mothers():

        # Retrieve and clean the search input
        search_text = search_entry.get().strip().lower()

        # Find mothers matching the name or telephone number
        matching_mothers = [
            mother for mother in mothers
            if search_text in mother.get("name", "").lower()
            or search_text in mother.get("phone", "")
        ]

        # Display the matching records
        display_mothers(matching_mothers)

    # =====================================================
    # SHOW ALL MOTHERS FUNCTION
    # =====================================================

    def show_all_mothers():

        # Clear the search input
        search_entry.delete(0, tk.END)

        # Display all registered mothers
        display_mothers(mothers)

    # Search button
    search_button = tk.Button(
        search_frame,
        text="Search",
        font=("Arial", 10, "bold"),
        bg="#087F73",
        fg="white",
        command=search_mothers
    )

    search_button.pack(side="left", padx=5)

    # Show all records button
    show_all_button = tk.Button(
        search_frame,
        text="Show All",
        font=("Arial", 10, "bold"),
        bg="#936339",
        fg="white",
        command=show_all_mothers
    )

    show_all_button.pack(side="left", padx=5)

    # Allow the Enter key to perform a search
    search_entry.bind(
        "<Return>",
        lambda event: search_mothers()
    )

    # Display all registered mothers when the screen opens
    display_mothers(mothers)


# =========================================================
# 7. MOTHER REGISTRATION SCREEN
# =========================================================

def show_mother_registration():

# Make the Entry widgets accessible to other functions
    global name_entry
    global phone_entry
    global age_entry
    global pregnancy_month_entry
    global email_entry

# Clear the previous screen
    for widget in main_content.winfo_children():
        widget.destroy()

# Registration heading
    mother_register = tk.Label(
        main_content,
        text="Register Mother Now",
        font=("Arial", 14, "bold"),
        fg="white",
        bg="#312048"
    )

    mother_register.pack(pady=8)

# Mother's full name
    name_label = tk.Label(
        main_content,
        text="Mother's Full Name:",
        font=("Arial", 12),
        bg="#F2F6F5"
    )

    name_label.pack(anchor="w", padx=25, pady=10)

    name_entry = tk.Entry(
        main_content,
        font=("Arial", 12),
        width=40
    )

    name_entry.pack(anchor="w", padx=25, pady=5)

    # Mother's telephone number
    phone_label = tk.Label(
        main_content,
        text="Enter Telephone Number:",
        font=("Arial", 12),
        bg="#F2F6F5"
    )

    phone_label.pack(anchor="w", padx=25, pady=10)

    phone_entry = tk.Entry(
        main_content,
        font=("Arial", 12),
        width=40
    )

    phone_entry.pack(anchor="w", padx=25, pady=5)

# Mother's age
    age_label = tk.Label(
        main_content,
        text="Enter Your Age:",
        font=("Arial", 12),
        bg="#F2F6F5"
    )

    age_label.pack(anchor="w", padx=25, pady=10)

    age_entry = tk.Entry(
        main_content,
        font=("Arial", 12),
        width=40
    )

    age_entry.pack(anchor="w", padx=25, pady=5)

    # Pregnancy month
    pregnancy_month_label = tk.Label(
        main_content,
        text="Enter Pregnancy Month (1-9):",
        font=("Arial", 12),
        bg="#F2F6F5"
    )

    pregnancy_month_label.pack(anchor="w", padx=25, pady=10)

    pregnancy_month_entry = tk.Entry(
        main_content,
        font=("Arial", 12),
        width=40
    )

    pregnancy_month_entry.pack(anchor="w", padx=25, pady=5)

    # Mother's email address
    email_label = tk.Label(
        main_content,
        text="Enter Email Address:",
        font=("Arial", 12),
        bg="#F2F6F5"
    )

    email_label.pack(anchor="w", padx=25, pady=10)

    email_entry = tk.Entry(
        main_content,
        font=("Arial", 12),
        width=40
    )

    email_entry.pack(anchor="w", padx=25, pady=5)

    # Save button
    save_button = tk.Button(
        main_content,
        text="Save Mother Record",
        font=("Arial", 12, "bold"),
        command=save_mother_record
    )

    save_button.pack(pady=15)



# =========================================================
# 8. APPOINTMENTS SCREEN
# =========================================================

def show_appointments():

    # Clear the previous screen
    for widget in main_content.winfo_children():
        widget.destroy()

    # =====================================================
    # 1. APPOINTMENTS PAGE HEADING
    # =====================================================

    maternal_appointment = tk.Label(
        main_content,
        text="MamaCare Maternal Appointments",
        font=("Arial", 18, "bold"),
        fg="white",
        bg="#34204E"
    )

    maternal_appointment.pack(pady=15)

    # =====================================================
    # 2. APPOINTMENT REGISTRATION FORM
    # =====================================================

    appointment_frame = tk.Frame(
        main_content,
        bg="#F2F6F5"
    )

    appointment_frame.pack(pady=10)

    # Mother's telephone number

    phone_label = tk.Label(
        appointment_frame,
        text="Mother's Telephone Number:",
        font=("Arial", 11),
        bg="#F2F6F5"
    )

    phone_label.grid(row=0, column=0, padx=10, pady=10, sticky="w")

    appointment_phone_entry = tk.Entry(
        appointment_frame,
        font=("Arial", 11),
        width=25
    )

    appointment_phone_entry.grid(row=0, column=1, padx=10, pady=10)

    # Appointment date

    date_label = tk.Label(
        appointment_frame,
        text="Appointment Date (YYYY-MM-DD):",
        font=("Arial", 11),
        bg="#F2F6F5"
    )

    date_label.grid(row=1, column=0, padx=10, pady=10, sticky="w")

    appointment_date_entry = tk.Entry(
        appointment_frame,
        font=("Arial", 11),
        width=25
    )

    appointment_date_entry.grid(row=1, column=1, padx=10, pady=10)

    # =====================================================
    # 3. DISPLAY APPOINTMENTS IN THE TABLE
    # =====================================================

    table_frame = tk.Frame(
        main_content,
        bg="#F2F6F5"
    )

    table_frame.pack(fill="both", expand=True, padx=20, pady=15)

    appointment_table = ttk.Treeview(
        table_frame,
        columns=("name", "phone", "appointment_date"),
        show="headings"
    )

    appointment_table.heading("name", text="Mother's Name")
    appointment_table.heading("phone", text="Telephone Number")
    appointment_table.heading("appointment_date", text="Appointment Date")

    appointment_table.column("name", width=180, anchor="center")
    appointment_table.column("phone", width=150, anchor="center")
    appointment_table.column("appointment_date", width=180, anchor="center")

    # Add vertical scrollbar

    scrollbar = ttk.Scrollbar(
        table_frame,
        orient="vertical",
        command=appointment_table.yview
    )

    appointment_table.configure(
        yscrollcommand=scrollbar.set
    )

    appointment_table.pack(side="left", fill="both", expand=True)

    scrollbar.pack(side="right", fill="y")

    # =====================================================
    # 4. FUNCTION TO DISPLAY ALL APPOINTMENTS
    # =====================================================

    def display_appointments():

        # Remove existing table rows

        for item in appointment_table.get_children():
            appointment_table.delete(item)

        # Retrieve appointments from every mother

        for mother in mothers:

            mother_appointments = mother.get("appointments", [])

            for appointment in mother_appointments:

                appointment_table.insert(
                    "",
                    "end",
                    values=(
                        mother.get("name", ""),
                        mother.get("phone", ""),
                        appointment
                    )
                )

    # =====================================================
    # 5. FUNCTION TO SCHEDULE AN APPOINTMENT
    # =====================================================

    def schedule_appointment():

        phone_number = appointment_phone_entry.get().strip()
        appointment_date = appointment_date_entry.get().strip()

        # Validate telephone number

        if not phone_number.isdigit() or len(phone_number) != 10:

            messagebox.showerror(
                "Validation Error",
                "Please enter a valid 10-digit telephone number."
            )

            return

        # Find the registered mother

        registered_mother = None

        for mother in mothers:

            if mother.get("phone") == phone_number:
                registered_mother = mother
                break

        if registered_mother is None:

            messagebox.showerror(
                "Mother Not Found",
                "No registered mother was found with this telephone number."
            )

            return

        # Validate appointment date

        try:

            appointment_day = datetime.strptime(
                appointment_date,
                "%Y-%m-%d"
            ).date()

        except ValueError:

            messagebox.showerror(
                "Invalid Date",
                "Please enter the date in YYYY-MM-DD format."
            )

            return

        # Prevent appointments in the past

        if appointment_day < date.today():

            messagebox.showerror(
                "Invalid Appointment Date",
                "Appointment date cannot be in the past."
            )

            return

        # Create appointments list if it does not exist

        registered_mother.setdefault("appointments", [])

        # Prevent duplicate appointments on the same date

        if appointment_date in registered_mother["appointments"]:

            messagebox.showerror(
                "Duplicate Appointment",
                "This mother already has an appointment on that date."
            )

            return

        # Add the appointment

        registered_mother["appointments"].append(appointment_date)

        # Save appointments into JSON

        try:

            with open("mothers.json", "w") as file:
                json.dump(mothers, file, indent=4)

        except OSError:

            # Remove the appointment if saving fails

            registered_mother["appointments"].remove(appointment_date)

            messagebox.showerror(
                "Saving Error",
                "The appointment could not be saved. Please try again."
            )

            return

        # Display success message

        messagebox.showinfo(
            "Appointment Successful",
            f"Appointment for {registered_mother.get('name', 'Mother')} "
            f"has been scheduled for {appointment_date}."
        )

        # Clear the input fields

        appointment_phone_entry.delete(0, tk.END)
        appointment_date_entry.delete(0, tk.END)

        # Refresh the appointment table

        display_appointments()

    # =====================================================
    # 6. SCHEDULE APPOINTMENT BUTTON
    # =====================================================

    schedule_button = tk.Button(
        main_content,
        text="Schedule Appointment",
        font=("Arial", 11, "bold"),
        fg="white",
        bg="#087F73",
        width=22,
        command=schedule_appointment
    )

    schedule_button.pack(pady=10)

    # =====================================================
    # 7. DISPLAY EXISTING APPOINTMENTS WHEN SCREEN OPENS
    # =====================================================

    display_appointments()


# =========================================================
# 9. HEALTH EDUCATION SCREEN
# =========================================================

def show_health_education_tips():

    # Clear the previous screen
    for widget in main_content.winfo_children():
        widget.destroy()

    # =====================================================
    # 1. HEALTH EDUCATION PAGE HEADING
    # =====================================================

    education_heading = tk.Label(
        main_content,
        text="MamaCare Health Education Centre",
        font=("Arial", 18, "bold"),
        fg="white",
        bg="#432738"
    )

    education_heading.pack(fill="x", pady=10)

    # =====================================================
    # 2. CREATE MAIN EDUCATION FRAME
    # =====================================================

    education_frame = tk.Frame(
        main_content,
        bg="#F2F6F5"
    )

    education_frame.pack(fill="both", expand=True, padx=15, pady=10)

    # =====================================================
    # 3. EDUCATIONAL CONTENT
    # =====================================================

    education_content = {

        "Antenatal Care": """
ANTENATAL CARE

Antenatal care (ANC) is the healthcare and support
a pregnant woman receives from qualified health
workers during pregnancy.

WHY IS ANTENATAL CARE IMPORTANT?

1. It helps monitor the health of the mother and baby.
2. It helps identify pregnancy complications early.
3. It provides important health information.
4. It helps prepare the mother for safe delivery.
5. It provides opportunities for recommended
   examinations, vaccinations and preventive care.

IMPORTANT TIPS:

- Begin antenatal care as soon as pregnancy is confirmed.
- Attend all recommended antenatal appointments.
- Follow the advice of qualified health workers.
- Carry your antenatal card whenever you visit
  a health facility.

Uganda's Ministry of Health recommends eight
antenatal care contacts during pregnancy.
""",

        "Pregnancy Nutrition": """
NUTRITION DURING PREGNANCY

Good nutrition supports the health and development
of both the mother and her unborn baby.

IMPORTANT NUTRITION TIPS:

1. Eat a balanced variety of foods.
2. Include fruits and vegetables in your meals.
3. Eat protein-rich foods such as beans, eggs,
   fish and meat where available.
4. Include foods such as milk and other
   nutritious sources of calcium.
5. Drink sufficient clean and safe water.
6. Eat regularly and maintain a healthy diet.

ADDITIONAL ADVICE:

- Take iron, folic acid and other supplements
  as recommended by your health worker.
- Avoid alcohol and smoking.
- Do not take medicines or herbal remedies
  without consulting a qualified health worker.

Remember: A balanced diet is important
throughout pregnancy.
""",

        "Pregnancy Hygiene": """
PERSONAL HYGIENE DURING PREGNANCY

Maintaining good personal hygiene helps support
the mother's general health and wellbeing.

IMPORTANT HYGIENE PRACTICES:

1. Bathe regularly and keep your body clean.
2. Wash your hands with soap and clean water.
3. Wear clean and comfortable clothing.
4. Maintain proper oral and dental hygiene.
5. Use clean and safe drinking water.
6. Keep food preparation areas clean.
7. Sleep under an insecticide-treated mosquito net
   to help prevent malaria.

GENERAL WELLBEING:

- Get enough rest and sleep.
- Engage in suitable physical activity as
  advised by your health worker.
- Avoid excessive physical strain.
- Attend recommended antenatal appointments.

Seek advice from a health worker whenever
you experience a health concern.
""",

        "Pregnancy Danger Signs": """
DANGER SIGNS DURING PREGNANCY

Some symptoms during pregnancy may indicate
a serious health problem.

SEEK IMMEDIATE MEDICAL ATTENTION IF YOU
EXPERIENCE ANY OF THESE SIGNS:

1. Vaginal bleeding.
2. Severe headache, especially with blurred vision.
3. Convulsions or fits.
4. Severe abdominal pain.
5. Difficulty breathing.
6. High fever or severe weakness.
7. Sudden or significant swelling of the face,
   hands or feet.
8. Severe or persistent vomiting.

IMPORTANT:

- Do not wait for your next scheduled appointment.
- Go to the nearest health facility immediately
  if you experience serious danger signs.
- Do not attempt to treat serious symptoms
  using unprescribed medicines or herbs.

Early medical attention can help protect
the mother and her baby.
""",

        "Postnatal Care": """
POSTNATAL CARE

Postnatal care refers to healthcare and support
provided to the mother and baby after childbirth.

IMPORTANT CARE PRACTICES:

1. Attend recommended postnatal check-ups.
2. Maintain good personal hygiene.
3. Eat nutritious meals and drink safe water.
4. Get enough rest and accept family support.
5. Follow professional advice on breastfeeding.
6. Keep the baby's environment clean and safe.
7. Follow the recommended immunisation schedule
   for the baby.

DANGER SIGNS AFTER CHILDBIRTH:

Seek immediate medical attention if the mother
experiences:

- Heavy vaginal bleeding.
- Severe headache or blurred vision.
- Convulsions or fits.
- High fever.
- Chest pain or difficulty breathing.
- Severe abdominal pain.

Also seek help if the mother experiences
persistent sadness, severe anxiety or thoughts
of harming herself or her baby.

Remember: Both mother and baby need care
after delivery.
""",

        "Birth Preparedness": """
BIRTH AND EMERGENCY PREPAREDNESS

Preparing for childbirth helps a mother and
her family plan for a safe delivery.

IMPORTANT PREPARATIONS:

1. Identify a suitable health facility for delivery.
2. Discuss your delivery plan with a health worker.
3. Arrange reliable transport to the health facility.
4. Prepare funds for transport and other needs.
5. Identify someone who can accompany and
   support you during childbirth.
6. Keep your antenatal card and important
   documents ready.
7. Know where to seek emergency medical care.

IMPORTANT REMINDER:

Do not wait for a scheduled appointment when
you experience pregnancy danger signs.

Seek help from a qualified health worker
whenever necessary.
"""
    }

    # =====================================================
    # 4. CREATE TOPIC NAVIGATION PANEL
    # =====================================================

    navigation_frame = tk.Frame(
        education_frame,
        bg="#07564F",
        width=210
    )

    navigation_frame.pack(side="left", fill="y", padx=(0, 12))

    navigation_frame.pack_propagate(False)

    navigation_heading = tk.Label(
        navigation_frame,
        text="EDUCATION TOPICS",
        font=("Arial", 11, "bold"),
        fg="white",
        bg="#07564F"
    )

    navigation_heading.pack(pady=15)

# =====================================================
# 5. CREATE EDUCATIONAL READING AREA
# =====================================================

    reading_frame = tk.Frame(
        education_frame,
        bg="white"
    )

    reading_frame.pack(side="right", fill="both", expand=True)

    topic_heading = tk.Label(
        reading_frame,
        text="Welcome to MamaCare Health Education",
        font=("Arial", 14, "bold"),
        fg="#07564F",
        bg="white"
    )

    topic_heading.pack(pady=15)

    # Create text widget

    education_text = tk.Text(
        reading_frame,
        font=("Arial", 11),
        wrap="word",
        bg="white",
        fg="#333333",
        padx=15,
        pady=10,
        relief="flat",
        height=20
    )

    education_text.pack(
        side="left",
        fill="both",
        expand=True,
        padx=(10, 0),
        pady=5
    )

    # Add vertical scrollbar

    education_scrollbar = ttk.Scrollbar(
        reading_frame,
        orient="vertical",
        command=education_text.yview
    )

    education_scrollbar.pack(
        side="right",
        fill="y",
        pady=5
    )

    education_text.configure(
        yscrollcommand=education_scrollbar.set
    )

    # =====================================================
    # 6. FUNCTION TO DISPLAY SELECTED EDUCATION TOPIC
    # =====================================================

    def display_education_topic(topic):

        topic_heading.config(text=topic)

        # Enable the text widget for editing

        education_text.config(state="normal")

        # Remove previously displayed information

        education_text.delete("1.0", tk.END)

        # Insert the selected educational information

        education_text.insert(
            tk.END,
            education_content[topic]
        )

        # Disable editing by the user

        education_text.config(state="disabled")

        # Start reading from the top

        education_text.yview_moveto(0)

    # =====================================================
    # 7. CREATE BUTTONS FOR EDUCATION TOPICS
    # =====================================================

    for topic in education_content:

        topic_button = tk.Button(
            navigation_frame,
            text=topic,
            font=("Arial", 10),
            fg="white",
            bg="#087F73",
            width=22,
            command=lambda selected_topic=topic:
                display_education_topic(selected_topic)
        )

        topic_button.pack(pady=7, padx=5)

    # =====================================================
    # 8. DISPLAY THE DEFAULT EDUCATION TOPIC
    # =====================================================

    display_education_topic("Antenatal Care")

    # =====================================================
    # 9. EDUCATIONAL DISCLAIMER
    # =====================================================

    education_disclaimer = tk.Label(
        main_content,
        text="Health education only. Always seek advice "
             "from a qualified health worker.",
        font=("Arial", 9, "italic"),
        fg="#555555",
        bg="#F2F6F5"
    )

    education_disclaimer.pack(pady=5)

# =========================================================
# 10. SETTINGS SCREEN
# =========================================================

def settings():

    # Clear the previous screen
    for widget in main_content.winfo_children():
        widget.destroy()

    # =====================================================
    # 1. SETTINGS PAGE HEADING
    # =====================================================

    page_settings = tk.Label(
        main_content,
        text="MamaCare Application Settings",
        font=("Arial", 20, "bold"),
        fg="white",
        bg="#07564F"
    )

    page_settings.pack(fill="x", pady=10)

    # =====================================================
    # 2. APPLICATION INFORMATION
    # =====================================================

    app_info_frame = tk.LabelFrame(
        main_content,
        text="Application Information",
        font=("Arial", 12, "bold"),
        fg="#07564F",
        bg="#F2F6F5",
        padx=20,
        pady=15
    )

    app_info_frame.pack(fill="x", padx=25, pady=15)

    app_information = [
        ("Application Name:", "MamaCare Connect"),
        ("Version:", "2.0"),
        ("Technology:", "Python and Tkinter"),
        ("Data Storage:", "JSON (mothers.json)"),
        ("Application Type:", "Desktop Application")
    ]

    for title, value in app_information:

        info_label = tk.Label(
            app_info_frame,
            text=f"{title}  {value}",
            font=("Arial", 11),
            fg="#333333",
            bg="#F2F6F5",
            anchor="w"
        )

        info_label.pack(fill="x", pady=5)

    # =====================================================
    # 3. DATA MANAGEMENT INFORMATION
    # =====================================================

    data_frame = tk.LabelFrame(
        main_content,
        text="Data Management",
        font=("Arial", 12, "bold"),
        fg="#07564F",
        bg="#F2F6F5",
        padx=20,
        pady=15
    )

    data_frame.pack(fill="x", padx=25, pady=10)

    data_message = tk.Label(
        data_frame,
        text=(
            "MamaCare Connect stores mother registration "
            "and appointment records in mothers.json.\n\n"
            "Keep regular backups of this file to protect "
            "your application data."
        ),
        font=("Arial", 10),
        fg="#333333",
        bg="#F2F6F5",
        justify="left",
        anchor="w"
    )

    data_message.pack(fill="x", pady=5)

    # =====================================================
    # 4. APPLICATION USAGE INFORMATION
    # =====================================================

    usage_frame = tk.LabelFrame(
        main_content,
        text="Important Information",
        font=("Arial", 12, "bold"),
        fg="#07564F",
        bg="#F2F6F5",
        padx=20,
        pady=15
    )

    usage_frame.pack(fill="x", padx=25, pady=10)

    usage_message = tk.Label(
        usage_frame,
        text=(
            "1. Register mothers using the registration form.\n"
            "2. View registered mothers in Maternal Records.\n"
            "3. Schedule antenatal appointments.\n"
            "4. Use Health Education for general maternal "
            "health information.\n\n"
            "Reminder: MamaCare provides educational and "
            "record-management support. It does not replace "
            "professional medical care."
        ),
        font=("Arial", 10),
        fg="#333333",
        bg="#F2F6F5",
        justify="left",
        anchor="w"
    )

    usage_message.pack(fill="x", pady=5)

    # =====================================================
    # 5. ABOUT MAMACARE
    # =====================================================

    about_label = tk.Label(
        main_content,
        text="MamaCare Connect V2.0 | Maternal Health Support System",
        font=("Arial", 10, "italic"),
        fg="#07564F",
        bg="#F2F6F5"
    )

    about_label.pack(pady=15)


# =========================================================
# SAVE AND VALIDATE MOTHER REGISTRATION
# =========================================================

def save_mother_record():

    # Retrieve information from the input fields
    mother_name = name_entry.get().strip()
    phone_number = phone_entry.get().strip()
    mother_age = age_entry.get().strip()
    pregnancy_month = pregnancy_month_entry.get().strip()
    email_address = email_entry.get().strip()

    # =====================================================
    # 1. VALIDATE MOTHER'S NAME
    # =====================================================

    if not mother_name:
        messagebox.showerror(
            "Validation Error",
            "Mother's name cannot be empty."
        )
        return

    if any(character.isdigit() for character in mother_name):
        messagebox.showerror(
            "Validation Error",
            "Mother's name cannot contain numbers."
        )
        return

    # =====================================================
    # 2. VALIDATE TELEPHONE NUMBER
    # =====================================================

    if not phone_number.isdigit() or len(phone_number) != 10:
        messagebox.showerror(
            "Validation Error",
            "Telephone number must contain exactly 10 digits."
        )
        return

    # =====================================================
    # 3. VALIDATE MOTHER'S AGE
    # =====================================================

    try:
        age = int(mother_age)

        if not 1 <= age <= 100:
            messagebox.showerror(
                "Validation Error",
                "Age must be between 1 and 100."
            )
            return

    except ValueError:
        messagebox.showerror(
            "Validation Error",
            "Please enter a valid numerical age."
        )
        return

    # =====================================================
    # 4. VALIDATE PREGNANCY MONTH
    # =====================================================

    try:
        month = int(pregnancy_month)

        if not 1 <= month <= 9:
            messagebox.showerror(
                "Validation Error",
                "Pregnancy month must be between 1 and 9."
            )
            return

    except ValueError:
        messagebox.showerror(
            "Validation Error",
            "Please enter a valid pregnancy month."
        )
        return

    # =====================================================
    # 5. VALIDATE EMAIL ADDRESS
    # =====================================================

    if (
        not email_address
        or " " in email_address
        or "@" not in email_address
        or "." not in email_address.split("@")[-1]
    ):
        messagebox.showerror(
            "Validation Error",
            "Please enter a valid email address."
        )
        return

    # =====================================================
    # 6. ORGANIZE INFORMATION INTO A DICTIONARY
    # =====================================================

    mother_record = {
        "name": mother_name,
        "phone": phone_number,
        "age": mother_age,
        "pregnancy_month": pregnancy_month,
        "email": email_address
    }

    # =====================================================
    # 7. ADD THE RECORD TO THE MOTHERS LIST
    # =====================================================

    mothers.append(mother_record)

    # =====================================================
    # 8. SAVE ALL MOTHER RECORDS INTO JSON
    # =====================================================

    with open("mothers.json", "w") as file:
        json.dump(mothers, file, indent=4)

    # =====================================================
    # 9. DISPLAY SUCCESS MESSAGE
    # =====================================================

    messagebox.showinfo(
        "Registration Successful",
        f"{mother_name} has been registered successfully!"
    )

    # =====================================================
    # 10. CLEAR THE REGISTRATION FORM
    # =====================================================

    name_entry.delete(0, tk.END)
    phone_entry.delete(0, tk.END)
    age_entry.delete(0, tk.END)
    pregnancy_month_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)




# =========================================================
# 12. CREATE THE SIDEBAR BUTTONS
# =========================================================

dashboard_button = create_sidebar_buttons(
    "My Dashboard",
    show_dashboard
)

register_button = create_sidebar_buttons(
    "Register Mother",
    show_mother_registration
)

records_button = create_sidebar_buttons(
    "Maternal Records",
    show_maternal_record
)

appointments_button = create_sidebar_buttons(
    "Appointments",
    show_appointments
)

education_button = create_sidebar_buttons(
    "Health Education",
    show_health_education_tips
)

settings_button = create_sidebar_buttons(
    "Settings",
    settings
)


# =========================================================
# 13. KEEP THE APPLICATION RUNNING
# =========================================================
show_dashboard()
root.mainloop()
