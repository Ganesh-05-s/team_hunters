import requests

url = "http://127.0.0.1:8000/auth/register"
data = {
    "full_name": "Test User",
    "email": "test@example.com",
    "phone": "1234567890",
    "password": "password",
    "role": "patient",
    "location": "Test Village"
}

try:
    response = requests.post(url, json=data)
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.text}")
except Exception as e:
    print(f"Error: {e}")
