import pydicom
from pydicom.dataset import Dataset, FileDataset
import datetime
import os

filename = "sample_dicom.dcm"
file_meta = Dataset()

ds = FileDataset(filename, {}, file_meta=file_meta, preamble=b"\0" * 128)

ds.PatientName = "Smith^Alice"
ds.PatientID = "P001"
ds.PatientBirthDate = "19800415"
ds.PatientSex = "F"
ds.StudyDate = datetime.date.today().strftime("%Y%m%d")
ds.Modality = "CT"
ds.StudyDescription = "Head CT Scan"

ds.save_as(filename)
print(f"✅ DICOM metadata file saved as: {filename}")
