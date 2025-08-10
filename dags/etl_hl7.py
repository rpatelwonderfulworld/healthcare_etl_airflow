import os

def run_hl7_etl():
    print("🔄 Starting HL7 ETL process...")
    
    hl7_folder = os.path.join(os.path.dirname(__file__), 'data', 'hl7')
    output_file = os.path.join(os.path.dirname(__file__), 'output', 'hl7_output.csv')
    
    # Make sure output directory exists
    os.makedirs(os.path.dirname(output_file), exist_ok=True)

    with open(output_file, 'w') as out_csv:
        out_csv.write("MessageType,PatientID,Timestamp\n")
        
        for file in os.listdir(hl7_folder):
            if file.endswith(".hl7"):
                with open(os.path.join(hl7_folder, file), 'r') as f:
                    content = f.read()
                    # Simulate parsing (you can use hl7apy or custom logic)
                    message_type = "ADT"
                    patient_id = "12345"
                    timestamp = "2025-01-01"
                    out_csv.write(f"{message_type},{patient_id},{timestamp}\n")
    
    print("✅ HL7 ETL completed successfully.")
