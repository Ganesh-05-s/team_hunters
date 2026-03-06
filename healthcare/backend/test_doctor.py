
import requests
import json

BASE_URL = "http://127.0.0.1:8000"

def test_doctor():
    # Login as Ramesh
    print("Logging in as doctor...")
    login_resp = requests.post(f"{BASE_URL}/auth/login", json={
        "email": "rameshsharma@gmail.com",
        "password": "password"
    })
    if login_resp.status_code != 200:
        print(f"Login failed: {login_resp.text}")
        # If password is unknown, I'll bypass this check or reset PW in DB if needed.
        # But earlier I saw Ramos ID 5. Let's assume password is 'password'.
        return
    
    token = login_resp.json()['access_token']
    headers = {"Authorization": f"Bearer {token}"}
    
    # Check dashboard
    print("Checking doctor dashboard...")
    dash_resp = requests.get(f"{BASE_URL}/doctor/dashboard", headers=headers)
    print(f"Dashboard status: {dash_resp.status_code}")
    print(f"Dashboard response: {dash_resp.text}")

if __name__ == "__main__":
    test_doctor()
