Multi-Utility Toolkit
A modular, menu-driven Python application that combines everyday date and time tools, mathematical calculations, random data generation, UUID creation, and file management in one console-based toolkit.
Overview
The Multi-Utility Toolkit is designed to demonstrate practical Python programming through a collection of reusable modules. Instead of running separate programs for each task, users can select an operation from the main menu and follow the on-screen instructions.
Features
Module	Available Operations
Date & Time	Show the current date and time, calculate the difference between two dates, use custom date formatting, run a stopwatch, and start a countdown timer.
Mathematics	Perform basic arithmetic, calculate factorials and compound interest, evaluate trigonometric functions and logarithms, and calculate the area of common shapes.
Random Generator	Generate random numbers and lists, create demo passwords and numeric OTPs, take random samples from a dataset, and play a dice game.
UUID Generator	Generate a UUID (Universally Unique Identifier).
File Operations	Create, write, read, append to, and update text files.
Module Explorer	Inspect available module attributes using Python's built-in dir() function.
Project Structure
Multi_Utility_Toolkit/
│
├── main.py
│
└── toolkit/
    ├── __init__.py
    ├── datetime_module.py
    ├── math_module.py
    ├── random_module.py
    ├── uuid_module.py
    └── file_module.py
Module Description
- main.py — Runs the application and displays the main menu.
- toolkit/__init__.py — Initializes the toolkit package.
- datetime_module.py — Contains date and time utilities.
- math_module.py — Contains mathematical calculations.
- random_module.py — Handles random number, list, password, sample, OTP, and dice generation.
- uuid_module.py — Generates UUID values.
- file_module.py — Performs basic text-file operations.
Requirements
- Python 3.8 or later recommended.
- No third-party packages are required. The project uses Python standard-library modules.
Getting Started
1. Get the project
Download or clone the repository, then open its folder in a terminal.
git clone <repository-url>
cd Multi_Utility_Toolkit
Replace <repository-url> with your GitHub repository URL.
2. Run the application
python main.py
On systems where Python is accessed using python3, use:
python3 main.py
How to Use
1. Run main.py.
2. Choose an option from the main menu by entering its number.
3. Follow the prompts and provide the required input.
4. Use the relevant Back to Main Menu option to return.
5. Choose Exit to close the application.
Main Menu Preview
===================================
Welcome to Multi-Utility Toolkit
===================================
1. Datetime and Time Operations
2. Mathematical Operations
3. Random Data Generation
4. Generate Unique Identifiers (UUID)
5. File Operations (Custom Module)
6. Explore Module Attributes (dir())
7. Exit
===================================
Python Concepts Demonstrated
- Functions and modular programming
- Python packages and imports
- Loops and conditional statements
- User input and output
- Exception handling with try and except
- Standard-library modules
- Basic file handling with pathlib
- Date and time handling
- Lists, strings, and random selection
Important Notes
- This is a command-line application; it does not provide a graphical user interface.
- The password and OTP features use Python's random module. They are included for programming practice and demonstrations, not for generating security-critical credentials.
- File operations act on the file path entered by the user. Check the path carefully before writing to or updating a file.
Future Improvements
Possible enhancements include a graphical user interface, automated tests, logging, and stronger secure-random generation for security-related features.
Author
[Your Name]
License
No license is currently specified. Add a LICENSE file if you intend to publish or distribute this project under a particular open-source license.
