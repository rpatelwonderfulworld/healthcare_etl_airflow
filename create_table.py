from sqlalchemy import create_engine, text

engine = create_engine("postgresql+psycopg2://postgres:admin123@localhost:5432/healthdata")

create_table_sql = """
BEGIN;

CREATE TABLE IF NOT EXISTS patients (
    patient_id VARCHAR PRIMARY KEY,
    first_name VARCHAR,
    last_name VARCHAR,
    birth_date DATE,
    gender VARCHAR
);

CREATE TABLE IF NOT EXISTS encounters (
    encounter_id VARCHAR PRIMARY KEY,
    patient_id VARCHAR REFERENCES patients(patient_id),
    encounter_date TIMESTAMP,
    type VARCHAR
);

CREATE TABLE IF NOT EXISTS observations (
    observation_id VARCHAR PRIMARY KEY,
    patient_id VARCHAR REFERENCES patients(patient_id),
    encounter_id VARCHAR REFERENCES encounters(encounter_id),
    observation_date TIMESTAMP,
    type VARCHAR,
    value VARCHAR,
    unit VARCHAR
);

COMMIT;
"""

try:
    with engine.connect() as conn:
        conn.execute(text(create_table_sql))
        print("✅ Tables created successfully in database: healthdata")
except Exception as e:
    print(f"❌ Failed to create tables: {e}")
