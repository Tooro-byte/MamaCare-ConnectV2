import tkinter as tk
# Create the main application window
root = tk.Tk()

# Set the window title
root.title("MamaCare Connect - Version 2.0")

# Set the window dimensions
root.geometry("900x600")

# create left sidebar
sidebar = tk.Frame(root, bg="#07564F", width=220)
sidebar.pack(fill="y", side="left")

# Create Main Content Workspace
main_content = tk.Frame(root, bg="#F2F6F5")
main_content.pack(fill="both", side="right", expand=True)

app_title = tk.Label(sidebar,
                     text="MamaCare",
                     font=("Arial", 20, "bold"),
                     bg="white",
                     fg="#E83BC8"    
                     )
app_title.pack(padx=28)

# =======================================================
# Function to create the Six button in the side bar
# =======================================================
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

# ================================================
# Function to display dashboard records
# ================================================
def show_dashboard():
    for widget in main_content.winfo_children():
            widget.destroy()
# Display information on the main screen
    dashboard_label = tk.Label(
        main_content,
        text="Welcome to MamaCare Connect Dashboard",
        font=("Arial", 20, "bold"),
        fg="#07564F",
        bg="#F2F6F5"
    )
    dashboard_label.pack(anchor="w", padx=25, pady=25)

# ====================================================
# Create a function to display Maternal records
# ====================================================
def show_maternal_record():
    for widget in main_content.winfo_children():
        widget.destroy()
    
    maternal_record = tk.Label(
        main_content,
        text="MamaCare Official Maternal Records",
        bg="#936339",
        fg="white",
        font=("Arial", 14, "bold")
    )
    maternal_record.pack(pady=8)
   
#==================================================
# Function to show appointments in the main Frame
#==================================================
    
def show_appointments():
        for widget in main_content.winfo_children():
            widget.destroy()
    
        appointments = tk.Label(
        main_content,
        text="Welcome to the Appointments Page",
        bg="#271244",
        fg="white",
        font=("Arial", 14, "bold")
    )
        appointments.pack(pady=8)

# =======================================================
# Function to register Mother
# =======================================================
def show_mother_registration():
    for widget in main_content.winfo_children():
        widget.destroy()
        
    mother_register = tk.Label(
        main_content,
        text="Register Mother Now",
        font=("Arial", 14, "bold"),
        fg="white",
        bg="#312048"
    )
    mother_register.pack(pady=8)

# =======================================================
# MamaCare Maternal Appointments
# =======================================================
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

# =======================================================
# MamaCare Health Education Page
# =======================================================
def show_health_education_tips():
    for widget in main_content.winfo_children():
        widget.destroy()
        
    education_tips = tk.Label(
        main_content,
        text="Welcome to MamaCare Health  Education Tips Page",
        font=("Arial", 14, "bold"),
        fg="white",
        bg="#432738"
    )
    education_tips.pack(pady=8)
    
# =======================================================
# MamaCare Settings Page
# =======================================================
def settings():
    for widget in main_content.winfo_children():
        widget.destroy()
        
    page_settings= tk.Label(
        main_content,
        text="Page settings",
        font=("Arial", 14, "bold"),
        fg="white",
        bg="#46EDCE",
    )
    page_settings.pack(pady=8)

# ========================================================
# Function calls to create the Sidebar buttons
# ========================================================
dashboard_button = create_sidebar_buttons("My DashBoard", show_dashboard)

register_button = create_sidebar_buttons("Register Mother", show_mother_registration)

records_button = create_sidebar_buttons("Maternal Records", show_maternal_record)

appointments_button = create_sidebar_buttons("Appointments", show_appointments)

education_button = create_sidebar_buttons("Health Education", show_health_education_tips)

settings_button = create_sidebar_buttons("Settings", settings)

# Keep the application running
root.mainloop()
