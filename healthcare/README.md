# Rural Healthcare Access Platform (RHAP)

A comprehensive, offline-first Progressive Web App (PWA) designed to provide healthcare access to rural citizens in low-bandwidth and offline environments.

---

## 🎯 Key Features

- **Offline-First Storage:** Uses IndexedDB and Service Workers to allow registration, appointment booking, and triage while offline.
- **AI Triage & Chatbot:** Rule-based symptom classifier and FAQ chatbot with voice support for low-literacy accessibility.
- **Role-Based Access:** Specialized dashboards and login portals for Patients, Doctors, Community Health Workers (CHW), and NGO Admins.
- **Resource Discovery:** Interactive map (Leaflet.js) to find nearby Primary Health Centers (PHCs) and medical camps.
- **Remote Consultation:** Tele-health scheduling with video/audio call simulation and prescription management.
- **Sync Manager:** Automatic and manual data synchronization with conflict resolution logs.

---

## 📂 Project Structure

```text
healthcare/
├── frontend/             # PWA Client
│   ├── css/              # Design System & Styling
│   ├── js/               # Modular Logic & IDB Handler
│   ├── login-*.html      # Specialized Entry Points
│   ├── dashboard-*.html  # Role-Specific Portals
│   ├── service-worker.js # Cache Strategy
│   └── manifest.json     # PWA Configuration
│
└── backend/              # Python Flask API
    ├── app.py            # Entry Point
    ├── config.py         # DB & Security Config
    ├── models/           # SQLAlchemy Data Models
    ├── routes/           # Blueprint APIs
    ├── ai/               # Symptom & Chatbot Engines
    └── offline/          # Sync & Conflict Handler
```

---

## 🚀 Setup & Execution

### 1. Backend Setup (Flask)
1. Navigate to the `backend/` directory.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the development server:
   ```bash
   python app.py
   ```
   *The API will be available at `http://localhost:8000`.*

### 2. Frontend Execution
1. Open the `frontend/` directory.
2. Serve the static files using any local server (e.g., Live Server in VS Code or `python -m http.server`).
3. Access `login-patient.html` to start as a citizen or `login-doctor.html` for staff.

---

## 🛠 Tech Stack

- **Frontend:** Vanilla HTML5, CSS3 (Custom Design System), JavaScript (ES6), IndexedDB, Service Workers, Leaflet.js, Chart.js.
- **Backend:** Python Flask, Flask-SQLAlchemy, Flask-JWT-Extended, Flask-CORS.
- **Database:** SQLite (default/mock) with PostgreSQL support for production.
- **Design:** Mobile-first, high-contrast, large-button UI with glassmorphism aesthetics.

---

## 🛡 Security & Privacy

- **JWT Auth:** Token-based security with role claims.
- **Field Masking:** Sensitive medical data is masked in UI profiles.
- **IDB Security:** Client-side persistence for immediate user autonomy.
- **Consent:** Patient consent required for all registration data.
