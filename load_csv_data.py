import pandas as pd
from sqlalchemy import create_engine
import db_config

# Connect to PostgreSQL
engine = create_engine(f"postgresql+psycopg2://{db_config.DB_USER}:{db_config.DB_PASS}@{db_config.DB_HOST}:{db_config.DB_PORT}/{db_config.DB_NAME}")

try:
    with engine.begin() as conn:
        print("📥 Loading patients.csv")
        patients_df = pd.read_csv("data/patients.csv")
        patients_df.to_sql("patients", con=conn, if_exists="append", index=False)

        print("📥 Loading encounters.csv")
        encounters_df = pd.read_csv("data/encounter.csv")
        encounters_df.to_sql("encounters", con=conn, if_exists="append", index=False)

        print("📥 Loading observations.csv")
        observations_df = pd.read_csv("observations.csv")
        observations_df.to_sql("observations", con=conn, if_exists="append", index=False)

        print("✅ Data loaded successfully from CSV files.")

except Exception as e:
    print(f"❌ Error loading CSV data: {e}")
