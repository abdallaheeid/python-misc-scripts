# Write a function to loop throgh a folder of dicom images and extract the patient id out of it and then create a folder for each
# patient and move the images to a destination with the patient id as the folder name.

import os
import pydicom
import shutil
import tqdm
def sort_patients(folder_path, destination_path):
    for filename in tqdm.tqdm(os.listdir(folder_path)):
        ds = pydicom.dcmread(os.path.join(folder_path, filename))
        patient_id = ds.PatientID
        if not os.path.exists(os.path.join(destination_path, patient_id)):
            os.makedirs(os.path.join(destination_path, patient_id))
        shutil.move(os.path.join(folder_path, filename), os.path.join(destination_path, patient_id, filename))
        
sort_patients(r"E:\Work\Demoliste\Luminos Q.namix Demolist", r"E:\Work\Demoliste\Luminos Q.namix Demolist-sorted")

