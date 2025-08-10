from sqlalchemy import create_engine, text

engine = create_engine("postgresql+psycopg2://postgres:admin123@localhost:5432/healthdata")

sample_data_sql = """
-- Insert patient
INSERT INTO patients (patient_id, first_name, last_name, birth_date, gender)
VALUES ('P001', 'Alice', 'Smith', '1980-04-15', 'female')
ON CONFLICT (patient_id) DO NOTHING;

-- Insert encounter
INSERT INTO encounters (encounter_id, patient_id, encounter_date, type)
VALUES ('E001', 'P001', '2023-12-01 10:00:00', 'inpatient')
ON CONFLICT (encounter_id) DO NOTHING;

-- Insert observation
INSERT INTO observations (observation_id, patient_id, encounter_id, observation_date, type, value, unit) 
VALUES ('O001', 'P001', 'E001', '2023-12-01 10:15:00', 'heart_rate', '72', 'bpm')
ON CONFLICT (observation_id) DO NOTHING;
"""

try:
    with engine.connect() as conn:
        conn.execute(text(sample_data_sql))
        print("✅ Sample data inserted successfully.")
except Exception as e:
    print(f"❌ Error inserting data: {e}")
