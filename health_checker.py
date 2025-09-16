import requests

apps = [
    "https://www.google.com",
    "https://www.github.com",
    "http://localhost:5000"  # Local test app
]

print("===== Application Health Check =====")

for url in apps:
    try:
        response = requests.get(url, timeout=5)
        if response.ok:
            print(f"{url} is UP (Status Code: {response.status_code})")
        else:
            print(f"{url} is DOWN (Status Code: {response.status_code})")
    except requests.RequestException as e:
        print(f"{url} is DOWN - Error: {e}")
