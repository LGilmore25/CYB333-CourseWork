# CYB333 Coursework and Projects

This repository contains coursework and programming projects completed for CYB333 Security Automation. It includes the midterm project and final project, with their respective files organized within the repository.


## Repository Organization

### Midterm Project: Python-Based TCP Client/Server and Port Scanning Project

This project involved developing two Python networking tools to demonstrate basic network communication and port scanning. The TCP client/server application establishes a connection between a client and server, allowing them to exchange messages and responses. The port scanner checks specified TCP ports on a target host and identifies which ports are open or closed.
The project also incorporated input validation, socket handling, timeouts, and error handling to improve reliability and account for different testing scenarios.

The following files are associated with the midterm project:
- `client.py` – TCP client program that connects to the server and exchanges messages.
- `server.py` – TCP server program that listens for incoming connections and responds to the client.
- `port_scanner.py` – Python port scanner that checks specified TCP ports and reports their status.

### Final Project: Python-Based Log Monitoring and Alerting System

The following files are associated with the final project:
- `main.py` – Provides the interactive menu, handles log file selection, and starts the analysis.
- `log_analyzer.py` – Reads and processes the selected log file, counts failed login attempts, identifies malformed entries, and generates the report.
- `sample_logs/` – Contains the sample log files used to test different activity scenarios.

The final project documentation, setup instructions, features, and testing information are provided below.


## Final Project Overview

This project is a Python-based security log analysis tool that examines individual log files for repeated failed login attempts. It counts failed attempts by username and generates a summary report showing the total number of failed attempts, the attempts associated with each user, and any security alerts.

The program analyzes one log file at a time using sample security logs. It does not perform live or real-time monitoring. The project focuses on identifying potentially suspicious login activity through log analysis.


## Features

- Reads individual security log files.
- Counts failed login attempts by username.
- Identifies users who meet or exceed the configured failed login threshold.
- Generates a summary report showing total failed attempts, counts by user, and security alerts.
- Tracks and reports malformed log entries.
- Skips comment lines in log files.
- Handles file-reading errors and invalid menu selections.
- Automatically finds and displays available `.log` files in the `sample_logs` folder.
- Allows users to select a log file through an interactive menu.


## Project Structure

```text
CYB333-CourseWork/
├── .gitignore
├── README.md
├── client.py
├── server.py
├── port_scanner.py
├── main.py
├── log_analyzer.py
└── sample_logs/
    ├── sample_control.log
    ├── sample_a.log
    ├── sample_b.log
    ├── sample_c.log
    ├── sample_d.log
    ├── sample_e.log
    └── sample_empty.log
```


## Requirements

- Python 3
- No external Python packages are required. The project uses Python's standard library.
- The project was developed and tested using Python 3.14.0.


## How to Run

1. Download or clone the project repository.
2. Open a terminal and navigate to the project folder.
3. Run the following command:
   ```bash
   python main.py
   ```
4. The program displays a menu of available log files found in the `sample_logs` folder.
5. Enter the number corresponding to the log file you want to analyze.
6. The program processes the selected file and displays the security log analysis report.
7. Enter `0` to exit the program.


## Sample Log Files

The project includes several sample log files designed to test different scenarios:
- `sample_control.log`: Baseline activity with multiple failed login attempts.
- `sample_a.log`: Normal login activity with no failed login attempts.
- `sample_b.log`: Failed login attempts that remain below the alert threshold.
- `sample_c.log`: A user reaches the alert threshold.
- `sample_d.log`: Multiple users meet or exceed the alert threshold.
- `sample_e.log`: Malformed entries mixed with valid log entries.
- `sample_empty.log`: An empty log file used to test how the program handles files with no entries.


## Alert Threshold

The program uses an alert threshold configured in `main.py`. The current threshold is set to 3 failed login attempts.
When a user's failed login count meets or exceeds this threshold, the program generates a security alert in the report.


## Limitations

Since this project was developed as an individual school project, the scope was kept manageable by focusing on analyzing individual log files rather than implementing live monitoring. The program was designed to automatically find available `.log` files in the `sample_logs` folder and display them for selection when it runs. In a real-world environment, log files could be automatically saved to a designated folder as they are generated, allowing a user to run the program and select a file for analysis without having to manually update the program each time.

A future enhancement could expand this functionality to continuously monitor incoming log activity, identify repeated failed login attempts as they occur, and generate alerts when suspicious activity reaches a configured threshold. The current project demonstrates the core log analysis and alerting functionality, without the additional complexity of real-time monitoring, due to scope constraints. It is also designed around the log entry format used in the included sample files and does not currently support other log formats.
