from collections import Counter

# Path to the log file
log_file = "access.log"

status_counter = Counter()
page_counter = Counter()
ip_counter = Counter()

# Read and analyze the log
with open(log_file, 'r') as f:
    for line in f:
        parts = line.split()
        if len(parts) < 9:
            continue  # skip invalid lines
        ip = parts[0]
        status = parts[8]
        page = parts[6]

        ip_counter[ip] += 1
        status_counter[status] += 1
        page_counter[page] += 1

# Print summary report
print("===== Log Analysis Report =====")
print(f"Total 404 Errors: {status_counter.get('404', 0)}\n")

print("Top 5 Requested Pages:")
for page, count in page_counter.most_common(5):
    print(f"{page} : {count} requests")

print("\nTop 5 IPs:")
for ip, count in ip_counter.most_common(5):
    print(f"{ip} : {count} requests")
