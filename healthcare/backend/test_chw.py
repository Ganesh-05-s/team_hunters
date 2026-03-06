
import requests

BASE_URL = "http://127.0.0.1:8000"

def test_chw_flow():
    # Login as CHW (Ajay)
    print("Logging in as CHW...")
    login_resp = requests.post(f"{BASE_URL}/auth/login", json={
        "email": "ajaymarimuthu07@gmail.com",
        "password": "password"
    })
    
    # If password is unknown, I'll reset it
    if login_resp.status_code != 200:
        print(f"Login failed: {login_resp.text}")
        return
        
    token = login_resp.json()['access_token']
    headers = {"Authorization": f"Bearer {token}"}
    
    import time
    reg_resp = requests.post(f"{BASE_URL}/chw/register-patient", headers=headers, json={
        "full_name": "New Field Patient",
        "email": f"field_{int(time.time())}@example.com",
        "phone": "9998887776",
        "location": "Remote Village",
        "medical_history": "None",
        "chronic_conditions": "None",
        "emergency_contact": "123"
    })
    print(f"Registration status: {reg_resp.status_code}")
    print(f"Registration response: {reg_resp.text}")
    
    # Check dashboard
    print("Checking CHW dashboard...")
    dash_resp = requests.get(f"{BASE_URL}/chw/dashboard", headers=headers)
    print(f"Dashboard status: {dash_resp.status_code}")
    # print(f"Dashboard response: {dash_resp.text}")
    data = dash_resp.json()
    patients = data.get('assigned_patients', [])
    print(f"Found {len(patients)} patients in region.")
    for p in patients:
        if p['name'] == "New Field Patient":
            print("SUCCESS: New patient found on dashboard!")

if __name__ == "__main__":
    test_chw_flow()
