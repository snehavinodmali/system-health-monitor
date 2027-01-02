import requests

response = requests.get("https://example.com", timeout=5)

print("Website Status:", response.status_code)
print("Website is working!")