import tkinter as tk
import json
from tkinter import ttk
from tkinter import messagebox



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

    for widget in main_content.winfo_children():
        widget.destroy()

    maternal_appointment = tk.Label(
        main_content,
        text="Welcome to MamaCare Maternal Appointments Page",
        font=("Arial", 14, "bold"),
        fg="white",
        bg="#34204E"
    )

    maternal_appointment.pack(pady=8)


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
        print("Mother's name cannot be empty.")
        return

    if any(character.isdigit() for character in mother_name):
        print("Mother's name cannot contain numbers.")
        return

# =====================================================
# 2. VALIDATE TELEPHONE NUMBER
# =====================================================

    if not phone_number.isdigit() or len(phone_number) != 10:
        print("Telephone number must contain exactly 10 digits.")
        return

# =====================================================
# 3. VALIDATE MOTHER'S AGE
# =====================================================

    try:
        age = int(mother_age)

        if not 1 <= age <= 100:
            print("Age must be between 1 and 100.")
            return

    except ValueError:
        print("Please enter a valid numerical age.")
        return

# =====================================================
# 4. VALIDATE PREGNANCY MONTH
# =====================================================

    try:
        month = int(pregnancy_month)

        if not 1 <= month <= 9:
            print("Pregnancy month must be between 1 and 9.")
            return

    except ValueError:
        print("Please enter a valid pregnancy month.")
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
        print("Please enter a valid email address.")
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

    print("Mother registered successfully!")
    print(mother_record)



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
