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

    for widget in main_content.winfo_children():
        widget.destroy()

    dashboard_label = tk.Label(
        main_content,
        text="Welcome to MamaCare Connect Dashboard",
        font=("Arial", 20, "bold"),
        fg="#07564F",
        bg="#F2F6F5"
    )

    dashboard_label.pack(anchor="w", padx=25, pady=25)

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

    for widget in main_content.winfo_children():
        widget.destroy()

    education_tips = tk.Label(
        main_content,
        text="Welcome to MamaCare Health Education Tips Page",
        font=("Arial", 14, "bold"),
        fg="white",
        bg="#432738"
    )

    education_tips.pack(pady=8)


# =========================================================
# 10. SETTINGS SCREEN
# =========================================================

def settings():

    for widget in main_content.winfo_children():
        widget.destroy()

    page_settings = tk.Label(
        main_content,
        text="Page Settings",
        font=("Arial", 14, "bold"),
        fg="white",
        bg="#46EDCE"
    )

    page_settings.pack(pady=8)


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

root.mainloop()
