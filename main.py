# Log Monitoring and Alerting System
# Main program entry point

from pathlib import Path
from log_analyzer import analyze_logs, generate_report

LOG_FOLDER = Path(__file__).resolve().parent / "sample_logs"
ALERT_THRESHOLD = 3  

def select_log_file():
    log_files = sorted(LOG_FOLDER.glob("*.log"))

    if not log_files:
        print("No log files found in the sample_logs folder.")
        return None

    print("\nAvailable Log Files:")

    for number, log_file in enumerate(log_files, start=1):
        print(f"{number}. {log_file.name}")

    print("0. Exit")

    while True:
        selection = input("\nEnter the number of the log file to analyze: ")

        if selection.isascii() and selection.isdecimal():
            selection = int(selection)

            if selection == 0:
                print("Exiting the program.")
                return None
            
            if 1 <= selection <= len(log_files):
                return log_files[selection - 1]

        print("Invalid selection. Please enter a number from the list.")

def main():
    if not isinstance(ALERT_THRESHOLD, int) or isinstance(ALERT_THRESHOLD, bool) or ALERT_THRESHOLD < 1:
        print("Error: ALERT_THRESHOLD must be a positive integer.")
        return  

    log_file = select_log_file()

    if log_file is None:
        return
    
    analysis_results = analyze_logs(log_file)

    if analysis_results is not None:
        failed_attempts, malformed_entries = analysis_results
        generate_report(failed_attempts, malformed_entries, ALERT_THRESHOLD)

if __name__ == "__main__":
    main()
