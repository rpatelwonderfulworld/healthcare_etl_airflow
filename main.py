from sqlalchemy import create_engine, text
import db_config

# Create connection engine
engine = create_engine(
    f"postgresql+psycopg2://{db_config.DB_USER}:{db_config.DB_PASS}@{db_config.DB_HOST}:{db_config.DB_PORT}/{db_config.DB_NAME}"
)

# Execute a simple test query
with engine.connect() as conn:
    result = conn.execute(text("SELECT version();"))
    for row in result:
        print("Connected to DB:", row[0])
