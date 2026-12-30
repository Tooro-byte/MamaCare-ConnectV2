# MamaCare Connect V2.0
### A Maternal Health Education and Antenatal Visit Management System

**Developer:** Richard Baluku  
**Technology:** Python, Tkinter  
**Version:** 2.0  
**Project Status:** Core Features Implemented


## 1. Project Overview

MamaCare Connect is a maternal health support application designed to support mothers and authorized healthcare workers in rural communities in Uganda.

Version 2.0 builds upon the initial console-based prototype by introducing a graphical user interface (GUI) using Python's Tkinter library.

The application aims to make maternal health information and antenatal visit management more accessible, organized, and user-friendly.

It provides a desktop environment for registering mothers, managing maternal records, scheduling antenatal appointments, and accessing maternal health education.

## 2. Project Objectives

- Provide an organized system for maternal records management.
- Support antenatal appointment scheduling and follow-up.
- Provide accessible maternal health education.
- Introduce an intuitive desktop interface for healthcare workers.
- Maintain maternal records and appointment information through persistent data storage.
- Develop practical software engineering skills through real-world problem solving.

## 3. Implemented Features

### 3.1 Dashboard

- Displays the total number of registered mothers.
- Displays the total number of scheduled appointments.
- Displays upcoming appointments.
- Shows recently registered mothers.
- Provides quick navigation to important application sections.

### 3.2 Mother Registration

- Graphical registration form built with Tkinter.
- Captures mother's name, telephone number, age, pregnancy month, and email address.
- Validates user input before saving records.
- Displays graphical success and error messages using Tkinter message boxes.
- Automatically clears the registration form after successful registration.

### 3.3 Maternal Records Management

- Displays registered mothers in a structured table using Tkinter Treeview.
- Shows mother's name, telephone number, age, pregnancy month, and email address.
- Provides a search function to retrieve records using the mother's name or telephone number.
- Supports displaying all registered records.

### 3.4 Antenatal Appointment Management

- Schedules appointments for registered mothers using their telephone numbers.
- Validates appointment dates.
- Prevents scheduling appointments in the past.
- Prevents duplicate appointments for the same mother on the same date.
- Supports multiple appointments for individual mothers.
- Displays scheduled appointments in a structured table.
- Saves appointment information in the JSON data file.

### 3.5 Maternal Health Education

Provides an interactive educational section with the following topics:

- Antenatal Care.
- Pregnancy Nutrition.
- Pregnancy Hygiene.
- Pregnancy Danger Signs.
- Postnatal Care.
- Birth and Emergency Preparedness.

Users can select educational topics from a navigation panel and read the corresponding information.

### 3.6 Settings

- Displays application information.
- Shows the application version and technologies used.
- Provides data storage information and backup guidance.
- Displays important application usage reminders.

### 3.7 Data Persistence

- Uses JSON for storing maternal records and appointment information.
- Loads previously saved records when the application starts.
- Maintains records between application sessions.
- Uses Python's JSON module for reading and writing application data.

## 4. Technologies Used

- **Python:** Main programming language.
- **Tkinter:** Graphical user interface development.
- **ttk:** Enhanced interface widgets, including Treeview tables and scrollbars.
- **JSON:** Persistent storage of maternal records and appointments.
- **Datetime:** Appointment date validation and management.

## 5. Project Roadmap

| Version | Description | Status |
|---|---|---|
| V1.0 | Console-based Python prototype | Completed |
| V2.0 | Tkinter desktop GUI application | Core features implemented |
| V3.0 | Enhanced Tkinter desktop application | Planned |
| V4.0 | Django web application | Planned |

## 6. Project Structure


MamaCare-ConnectV2/
│
├── main.py
├── mothers.json
├── README.md
└── .gitignore


**Note:** `mothers.json` is the application's local data file and should be excluded from version control to protect personal information.

## 7. Development Philosophy

This project is being developed incrementally, with emphasis on:

- Understanding programming concepts.
- Writing readable and maintainable code.
- Building user-friendly graphical interfaces.
- Implementing input validation and error handling.
- Applying practical software engineering principles.
- Solving real-world problems through software development.

## 8. Future Improvements

Potential improvements for future versions include:

- Updating existing maternal records.
- Deleting maternal records with confirmation.
- Individual maternal profile views.
- Improved appointment management.
- Enhanced dashboard functionality.
- More advanced data management.
- Database integration and multi-user support in the future web application.

## 9. Disclaimer

MamaCare Connect is an educational software development project intended to support maternal health information and record management.

It is not a substitute for professional medical advice, diagnosis, or treatment. Mothers should consult qualified healthcare professionals for medical care and guidance.

## 10. Author

**Richard Baluku**

GitHub: [Tooro-byte](https://github.com/Tooro-byte)