import os
import json

def run_fhir_etl():
    print("🔄 Starting FHIR ETL process...")
    
    fhir_folder = os.path.join(os.path.dirname(__file__), 'data', 'fhir')
    output_file = os.path.join(os.path.dirname(__file__), 'output', 'fhir_output.csv')

    os.makedirs(os.path.dirname(output_file), exist_ok=True)

    with open(output_file, 'w') as out_csv:
        out_csv.write("ResourceType,PatientID,Name\n")
        
        for file in os.listdir(fhir_folder):
            if file.endswith(".json"):
                with open(os.path.join(fhir_folder, file), 'r') as f:
                    resource = json.load(f)
                    resource_type = resource.get("resourceType", "Unknown")
                    patient_id = resource.get("id", "N/A")
                    name = resource.get("name", [{"text": "Unknown"}])[0].get("text", "Unknown")
                    out_csv.write(f"{resource_type},{patient_id},{name}\n")
    
    print("✅ FHIR ETL completed successfully.")
