import psutil
import requests

# Check CPU usage
print("CPU Usage:", psutil.cpu_percent(interval=1), "%")

# Check if website is reachable
response = requests.get("https://www.google.com")
print("Google Status Code:", response.status_code)
