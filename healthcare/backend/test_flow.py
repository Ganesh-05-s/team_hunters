
import requests
import json

BASE_URL = "http://127.0.0.1:8000"

def test_flow():
    # Login
    print("Logging in...")
    login_resp = requests.post(f"{BASE_URL}/auth/login", json={
        "email": "test@example.com",
        "password": "password"
    })
    if login_resp.status_code != 200:
        print(f"Login failed: {login_resp.text}")
        return
    
    token = login_resp.json()['access_token']
    headers = {"Authorization": f"Bearer {token}"}
    
    # Book appointment
    print("Booking appointment...")
    book_resp = requests.post(f"{BASE_URL}/consultation/book", headers=headers, json={
        "doctor_id": 5,
        "time": "2026-06-12T10:30",
        "symptoms": "Test symptoms"
    })
    print(f"Book status: {book_resp.status_code}")
    print(f"Book response: {book_resp.text}")
    
    # Check history
    print("Checking history...")
    hist_resp = requests.get(f"{BASE_URL}/consultation/history", headers=headers)
    print(f"History status: {hist_resp.status_code}")
    print(f"History response: {hist_resp.text}")

if __name__ == "__main__":
    test_flow()
