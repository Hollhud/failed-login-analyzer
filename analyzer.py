import csv
import sys

FAILED_LOGIN_THRESHOLD = 10
FAILED_IP_THRESHOLD = 5


def parse_log(filepath):
    """
    Read a login CSV file and return counts of successes/failures,
    plus failed-attempt tallies by username and by IP address.
    Raises FileNotFoundError if the file doesn't exist.
    """
    failed_logins = {}
    failed_ips = {}
    successful_count = 0
    failed_count = 0

    with open(filepath, "r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            # Skip malformed rows instead of crashing on them
            if not all(k in row for k in ("username", "status", "ip_address")):
                continue

            username = row["username"]
            status = row["status"]
            ip_address = row["ip_address"]

            if status == "failed":
                failed_count += 1
                failed_logins[username] = failed_logins.get(username, 0) + 1
                failed_ips[ip_address] = failed_ips.get(ip_address, 0) + 1
            elif status == "success":
                successful_count += 1

    return {
        "successful_count": successful_count,
        "failed_count": failed_count,
        "failed_logins": failed_logins,
        "failed_ips": failed_ips,
    }


def get_top_offender(counts):
    """Return (key, count) for the highest count in a dict, or (None, 0) if empty."""
    if not counts:
        return None, 0
    top_key = max(counts, key=counts.get)
    return top_key, counts[top_key]


def check_thresholds(failed_logins, failed_ips):
    """Return a list of warning strings for any user/IP over threshold."""
    warnings = []
    for username, count in failed_logins.items():
        if count >= FAILED_LOGIN_THRESHOLD:
            warnings.append(
                f"WARNING: {username} exceeded the failed login "
                f"threshold with {count} attempts."
            )
    for ip, count in failed_ips.items():
        if count >= FAILED_IP_THRESHOLD:
            warnings.append(
                f"WARNING: IP {ip} exceeded the failed login "
                f"threshold with {count} attempts."
            )
    return warnings


def generate_report(results, output_path="report.txt"):
    """Write the full security report to a text file."""
    failed_logins = results["failed_logins"]
    failed_ips = results["failed_ips"]

    # Sort worst offenders first, rather than CSV row order
    sorted_users = sorted(failed_logins.items(), key=lambda x: -x[1])
    sorted_ips = sorted(failed_ips.items(), key=lambda x: -x[1])

    top_user, top_user_count = get_top_offender(failed_logins)
    top_ip, top_ip_count = get_top_offender(failed_ips)
    warnings = check_thresholds(failed_logins, failed_ips)

    with open(output_path, "w") as report:
        report.write(f"Total successful logins: {results['successful_count']}\n")
        report.write(f"Total failed logins: {results['failed_count']}\n\n")
        report.write("Failed Login Security Report\n")
        report.write("============================\n\n")

        for username, count in sorted_users:
            report.write(f"{username}: {count} failed login attempts\n")

        report.write("\nFailed Logins by IP Address:\n")
        for ip, count in sorted_ips:
            report.write(f"{ip}: {count} failed login attempts\n")

        if top_user:
            report.write(f"\nTop Failed User: {top_user} ({top_user_count} attempts)\n")
        if top_ip:
            report.write(f"Top Failed IP: {top_ip} ({top_ip_count} attempts)\n")

        report.write("\nPotential Security Alerts:\n")
        if warnings:
            for warning in warnings:
                report.write(warning + "\n")
        else:
            report.write("No suspicious activity detected.\n")


def main():
    input_path = "login_data.csv"
    try:
        results = parse_log(input_path)
    except FileNotFoundError:
        print(f"Error: could not find '{input_path}'. "
              f"Make sure the file is in the same directory as this script.")
        sys.exit(1)

    generate_report(results)
    print("Analysis complete. Report generated as report.txt")


if __name__ == "__main__":
    main()