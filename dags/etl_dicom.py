import os
import pydicom

def run_dicom_etl():
    print("🔄 Starting DICOM ETL process...")
    
    dicom_folder = os.path.join(os.path.dirname(__file__), 'data', 'dicom')
    output_file = os.path.join(os.path.dirname(__file__), 'output', 'dicom_output.csv')

    os.makedirs(os.path.dirname(output_file), exist_ok=True)

    with open(output_file, 'w') as out_csv:
        out_csv.write("PatientName,PatientID,Modality\n")
        
        for file in os.listdir(dicom_folder):
            if file.endswith(".dcm"):
                ds = pydicom.dcmread(os.path.join(dicom_folder, file))
                name = ds.get("PatientName", "Unknown")
                pid = ds.get("PatientID", "N/A")
                modality = ds.get("Modality", "N/A")
                out_csv.write(f"{name},{pid},{modality}\n")
    
    print("✅ DICOM ETL completed successfully.")
