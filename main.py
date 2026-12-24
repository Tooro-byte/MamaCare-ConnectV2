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

welcome_label = tk.Label(main_content,
                         text="Welcome Back!",
                         font=("Arial", 22, "bold"),
                         fg="#07564F",
                         bg="#F2F6F5"
                         )
welcome_label.pack(anchor="w", padx=25, pady="25")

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

def show_dashboard():

    dashboard_label = tk.Label(
        main_content,
        text="Welcome to MamaCare Connect Dashboard",
        font=("Arial", 20, "bold"),
        fg="#07564F",
        bg="#F2F6F5"
    )

    dashboard_label.pack(anchor="w", padx=25, pady=25)
    

# Function calls to create the buttons
dashboard_button = create_sidebar_buttons("My DashBoard", show_dashboard)

register_button = create_sidebar_buttons("Register Mother", command=None)

records_button = create_sidebar_buttons("Maternal Records", command=None)

appointments_button = create_sidebar_buttons("Appointments", command=None)

education_button = create_sidebar_buttons("Health Education", command=None)

settings_button = create_sidebar_buttons("Settings", command=None)

# Keep the application running
root.mainloop()
