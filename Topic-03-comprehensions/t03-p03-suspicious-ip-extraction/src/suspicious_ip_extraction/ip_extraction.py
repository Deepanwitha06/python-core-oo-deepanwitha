"""
Program: Suspicious IP Extraction from Server Logs

Description:
Identifies unique IP addresses that generate server errors
and counts the number of errors caused by each IP.

Concepts: Set comprehension, dictionary comprehension,
          string splitting, filtering, and sorting.
"""

logs = [
    "10.0.0.1 GET /home 200",
    "10.0.0.2 POST /pay 500",
    "10.0.0.3 GET /cart 502",
    "10.0.0.2 GET /pay 503"
]


def extract_suspicious_ips(logs):
    # Extract IP and status code from each log entry.
    error_logs = [
        (line.split()[0], int(line.split()[3]))
        for line in logs
        if int(line.split()[3]) >= 500
    ]

    # Collect unique IP addresses using set comprehension.
    unique_ips = {
        ip for ip, status in error_logs
    }

    # Count errors caused by each unique IP.
    error_counts = {
        ip: sum(1 for log_ip, status in error_logs if log_ip == ip)
        for ip in unique_ips
    }

    return sorted(unique_ips), error_counts


ips, counts = extract_suspicious_ips(logs)

print("Suspicious IPs:", ips)
print("Error Counts:", counts)
