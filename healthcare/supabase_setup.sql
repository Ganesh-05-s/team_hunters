-- RURAL HEALTHCARE ACCESS PLATFORM
-- Database Initialization Script for Supabase (PostgreSQL)

-- 1. Create Users Table
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    email VARCHAR(120) UNIQUE NOT NULL,
    phone VARCHAR(20) UNIQUE NOT NULL,
    password_hash VARCHAR(128) NOT NULL,
    role VARCHAR(20) NOT NULL, -- 'patient', 'doctor', 'chw', 'ngo'
    full_name VARCHAR(120) NOT NULL,
    location VARCHAR(120),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    
    -- Patient specific
    medical_history TEXT,
    chronic_conditions TEXT,
    emergency_contact VARCHAR(50),
    
    -- Doctor/CHW specific
    qualification VARCHAR(100),
    region VARCHAR(100),
    availability VARCHAR(200)
);

-- 2. Create Appointments Table
CREATE TABLE appointments (
    id SERIAL PRIMARY KEY,
    patient_id INTEGER REFERENCES users(id) ON DELETE CASCADE NOT NULL,
    doctor_id INTEGER REFERENCES users(id) ON DELETE SET NULL,
    scheduled_time TIMESTAMP WITH TIME ZONE NOT NULL,
    status VARCHAR(20) DEFAULT 'pending', -- 'pending', 'confirmed', 'completed', 'canceled'
    symptoms TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- 3. Create Consultation Records Table
CREATE TABLE consultation_records (
    id SERIAL PRIMARY KEY,
    appointment_id INTEGER REFERENCES appointments(id) ON DELETE CASCADE NOT NULL,
    doctor_notes TEXT,
    diagnosis TEXT,
    audio_video_log VARCHAR(255),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- 4. Create IoT Readings Table
CREATE TABLE iot_readings (
    id SERIAL PRIMARY KEY,
    patient_id INTEGER REFERENCES users(id) ON DELETE SET NULL,
    chw_id INTEGER REFERENCES users(id) ON DELETE CASCADE NOT NULL,
    reading_type VARCHAR(50) NOT NULL, -- 'SPO2', 'HR', 'Temp', 'BP', etc.
    value FLOAT NOT NULL,
    unit VARCHAR(20),
    timestamp TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    device_id VARCHAR(100)
);

-- 5. Create Triage Results Table
CREATE TABLE triage_results (
    id SERIAL PRIMARY KEY,
    patient_id INTEGER REFERENCES users(id) ON DELETE CASCADE NOT NULL,
    symptoms TEXT NOT NULL,
    severity VARCHAR(20) NOT NULL, -- 'Mild', 'Moderate', 'Emergency'
    recommendation TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- 6. Create Prescriptions Table
CREATE TABLE prescriptions (
    id SERIAL PRIMARY KEY,
    consultation_id INTEGER REFERENCES consultation_records(id) ON DELETE CASCADE NOT NULL,
    patient_id INTEGER REFERENCES users(id) ON DELETE CASCADE NOT NULL,
    doctor_id INTEGER REFERENCES users(id) ON DELETE CASCADE NOT NULL,
    medication_list TEXT NOT NULL,
    dosage_instructions TEXT NOT NULL,
    prescription_image VARCHAR(255),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- 7. Create Health Facilities Table
CREATE TABLE health_facilities (
    id SERIAL PRIMARY KEY,
    name VARCHAR(150) NOT NULL,
    facility_type VARCHAR(50) NOT NULL, -- 'PHC', 'Hospital', 'Medical Camp', 'Ambulance'
    latitude FLOAT NOT NULL,
    longitude FLOAT NOT NULL,
    address VARCHAR(255),
    contact_info VARCHAR(100),
    services_available TEXT,
    is_operational BOOLEAN DEFAULT TRUE,
    last_updated TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- 8. Create NGO Resources Table
CREATE TABLE ngo_resources (
    id SERIAL PRIMARY KEY,
    ngo_name VARCHAR(150) NOT NULL,
    resource_type VARCHAR(50) NOT NULL, -- 'Food', 'Medicine', 'Logistics', 'Water'
    quantity VARCHAR(100),
    region VARCHAR(100) NOT NULL,
    last_updated TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Add Index for frequent queries
CREATE INDEX idx_users_email ON users(email);
CREATE INDEX idx_users_role ON users(role);
CREATE INDEX idx_appointments_patient ON appointments(patient_id);
CREATE INDEX idx_appointments_status ON appointments(status);
