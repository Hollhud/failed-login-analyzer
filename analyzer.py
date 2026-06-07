import csv

FAILED_LOGIN_THRESHOLD = 10
FAILED_IP_THRESHOLD = 5

failed_logins = {}
failed_ips = {}
successful_count = 0
failed_count = 0

# Read login data
with open("login_data.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        username = row["username"]
        status = row["status"]
        ip_address = row["ip_address"]

        if status == "failed":
            failed_count += 1

            failed_logins[username] = (
                failed_logins.get(username, 0) + 1
            )

            failed_ips[ip_address] = (
                failed_ips.get(ip_address, 0) + 1
            )

        elif status == "success":
            successful_count += 1

# Generate report
with open("report.txt", "w") as report:

    report.write(f"Total successful logins: {successful_count}\n")
    report.write(f"Total failed logins: {failed_count}\n")
    report.write("\n")

    report.write("Failed Login Security Report\n")
    report.write("============================\n\n")

    # Failed logins by user
    for username, count in failed_logins.items():
        report.write(
            f"{username}: {count} failed login attempts\n"
        )

    # Failed logins by IP
    report.write("\nFailed Logins by IP Address:\n")

    for ip, count in failed_ips.items():
        report.write(
            f"{ip}: {count} failed login attempts\n"
        )

    # Top failed user
    if failed_logins:
        top_user = max(
            failed_logins,
            key=failed_logins.get
        )

        report.write(
            f"\nTop Failed User: "
            f"{top_user} "
            f"({failed_logins[top_user]} attempts)\n"
        )

    # Top failed IP
    if failed_ips:
        top_ip = max(
            failed_ips,
            key=failed_ips.get
        )

        report.write(
            f"Top Failed IP: "
            f"{top_ip} "
            f"({failed_ips[top_ip]} attempts)\n"
        )

    # Security alerts
    report.write("\nPotential Security Alerts:\n")

    alert_found = False

    for username, count in failed_logins.items():
        if count >= FAILED_LOGIN_THRESHOLD:
            report.write(
                f"WARNING: {username} exceeded "
                f"the failed login threshold "
                f"with {count} attempts.\n"
            )
            alert_found = True
            
    for ip, count in failed_ips.items():
        if count >= FAILED_IP_THRESHOLD:
            report.write(
                f"WARNING: IP {ip} exceeded "
                f"the failed login threshold "
                f"with {count} attempts.\n"
            )
            alert_found = True
    if not alert_found:
        report.write(
            "No suspicious activity detected.\n"
        )

print("Analysis complete. Report generated as report.txt")

