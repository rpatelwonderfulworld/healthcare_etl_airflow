import hl7
import psycopg2
import os

# === UPDATE THESE VALUES ===
DB_HOST = "localhost"
DB_PORT = 5432
DB_NAME = "healthdata"         # Make sure this DB exists!
DB_USER = "postgres"
DB_PASS = "admin123"           # Your PostgreSQL password

# Connect to PostgreSQL
try:
    conn = psycopg2.connect(
        host=DB_HOST,
        port=DB_PORT,
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASS
    )
    cur = conn.cursor()
    print(f"🧭 Connected to database: {DB_NAME}")
except Exception as e:
    print(f"❌ Failed to connect to database: {e}")
    exit(1)

def parse_and_insert_hl7(file_path):
    print(f"🔍 Checking file path: {file_path}")
    abs_path = os.path.abspath(file_path)
    print(f"📁 Absolute path: {abs_path}")

    with open(file_path, 'r') as f:
        raw_message = f.read()

    # Convert escaped newlines (\\n) to real newlines, then convert to \r which HL7 expects
    message = raw_message.encode('utf-8').decode('unicode_escape')
    segments = message.strip().split("\n")
    hl7_message = hl7.parse('\r'.join(segments))

    print("✅ Parsed HL7 successfully")
    print("📦 Segments found:")
    for segment in hl7_message:
        print(f"  - {segment[0]}")

    try:
        pid = hl7_message.segment('PID')
        print(f"✅ PID Segment Found: {'|'.join(str(field) for field in pid)}")

        patient_id = pid[3][0]
        last_name = pid[5][0][0]
        first_name = pid[5][0][1]
        birth_date = pid[7][0]
        gender = 'female' if pid[8][0] == 'F' else 'male'

        cur.execute("""
            INSERT INTO patients (patient_id, first_name, last_name, birth_date, gender)
            VALUES (%s, %s, %s, %s, %s)
            ON CONFLICT (patient_id) DO NOTHING;
        """, (patient_id, first_name, last_name, birth_date, gender))
        print("🧍 Inserted patient record")

        pv1 = hl7_message.segment('PV1')
        encounter_id = "E001"
        encounter_date = "2023-07-12 12:00:00"
        encounter_type = "inpatient"

        cur.execute("""
            INSERT INTO encounters (encounter_id, patient_id, encounter_date, type)
            VALUES (%s, %s, %s, %s)
            ON CONFLICT (encounter_id) DO NOTHING;
        """, (encounter_id, patient_id, encounter_date, encounter_type))
        print("🏥 Inserted encounter record")

        obx = hl7_message.segment('OBX')
        observation_id = "O001"
        obs_date = "2023-07-12 12:05:00"
        obs_type = str(obx[3][1]) if len(obx[3]) > 1 else str(obx[3])
        obs_value = str(obx[5])
        obs_unit = str(obx[6])

        cur.execute("""
            INSERT INTO observations (observation_id, patient_id, encounter_id, observation_date, type, value, unit)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
            ON CONFLICT (observation_id) DO NOTHING;
        """, (observation_id, patient_id, encounter_id, obs_date, obs_type, obs_value, obs_unit))
        print("🔬 Inserted observation record")

        conn.commit()
        print("✅ All HL7 data inserted into DB")

    except Exception as e:
        print(f"❌ Error inserting HL7 data: {e}")

if __name__ == "__main__":
    parse_and_insert_hl7("data/hl7_sample.hl7")
