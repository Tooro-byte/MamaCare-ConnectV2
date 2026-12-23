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
main_content.pack(fill="both", side="right", expand="True")

welcome_label = tk.Label(main_content,
                         text="Welcome Back!",
                         font=("Arial", 22, "bold"),
                         fg="#07564F",
                         bg="#F2F6F5"
                         )
welcome_label.pack(anchor="w", padx="25", pady="25")

app_title = tk.Label(sidebar,
                     text="MamaCare",
                     font=("Arial", 20, "bold"),
                     bg="white",
                     fg="#E83BC8"    
                     )
app_title.pack(padx=28)

dashboard_button = tk.Label(sidebar,
                            text="My DashBoard",
                            font=("Arial", 14),
                            fg="white",
                            bg="#087F73",
                            width=25
                            )
dashboard_button.pack(pady=8)

# Keep the application running
root.mainloop()
