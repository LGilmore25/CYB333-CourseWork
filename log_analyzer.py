# Log Analyzer
# Reads a security log file and counts failed login attempts for each user.

def analyze_logs(log_file):
    failed_attempts = {}
    malformed_entries = 0

    try:
        with open(log_file, 'r', encoding='utf-8') as file:
            for line in file:

                if line.lstrip().startswith("#"):
                    continue
                
                if "Failed login attempt" in line:
                    marker = "Failed login attempt for user '"

                    if marker in line:
                        user_part = line.split(marker, 1)[1]

                        if "'" in user_part:
                            user = user_part.split("'", 1)[0]

                            if user.strip():
                                if user in failed_attempts:
                                    failed_attempts[user] += 1
                                else:
                                    failed_attempts[user] = 1
                            else:
                                malformed_entries += 1
                        else:
                            malformed_entries += 1
                    else:
                        malformed_entries += 1

    except (OSError, UnicodeDecodeError) as error:
        print(f"Error reading the security log file: {error}")
        return None

    return failed_attempts, malformed_entries

def generate_report(failed_attempts, malformed_entries, alert_threshold):
    total_attempts = sum(failed_attempts.values())

    print("\n" + "=" *50)
    print("          SECURITY LOG ANALYSIS REPORT")
    print("=" *50)

    print(f"Total failed login attempts: {total_attempts}")
    print(f"Malformed log entries skipped: {malformed_entries}")

    print("\nFailed Attempts by User:")
    if failed_attempts:
        for user, count in sorted(failed_attempts.items()):
            print(f"{user}: {count}")

    else:
        print("No failed login attempts found.")

    print("\nSecurity Alerts:")
    alerts_found = False

    for user, count in sorted(failed_attempts.items()):
        if count >= alert_threshold:
            print(f"[!]: {user} - {count} failed login attempts")
            alerts_found = True

    if not alerts_found:
        print("No users exceeded the failed login threshold.")

    print("\nAnalysis complete.")
    print("=" *50)
