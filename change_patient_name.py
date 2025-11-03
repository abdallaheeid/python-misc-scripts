import os
import shutil
import pydicom
import warnings
import pathlib

# Suppress specific warnings from pydicom
warnings.filterwarnings("ignore")


def change_pateint_name(src_dir, dest_dir):
    """Copy DICOM files from src_dir to dest_dir, maintaining folder structure."""
    for root, dirs, files in os.walk(src_dir):
        for file in files:
            file_path = os.path.join(root, file)

            # get the manufacture model name
            ds = pydicom.dcmread(file_path)

            try:
                patient_name = str(ds['PatientName'].value)
                study_description = str(ds['StudyDescription'].value)
                print(f"Patient Name: {patient_name}")
                
                # replace the first name before ^ to US
                splits_patient_name = patient_name.split("^")
                if "US" in study_description:
                    splits_patient_name[0] = "US"
                    new_patient_name = "^".join(splits_patient_name)
                elif "MR" in study_description:
                    splits_patient_name[0] = "MR"
                    new_patient_name = "^".join(splits_patient_name)
                elif "IN 2D" in study_description:
                    splits_patient_name[0] = "MAMMOMAT Inspiration"
                    new_patient_name = "^".join(splits_patient_name)
                elif "Senographe Pristina" in study_description:
                    splits_patient_name[0] = "Senographe Pristina"
                    new_patient_name = "^".join(splits_patient_name)
                else:
                    new_patient_name = patient_name
                ds['PatientName'].value = new_patient_name

                print(f"New Patient Name: {ds['PatientName'].value}")
                

            except Exception as e:
                print(f"Error: {e}")
                print("No Manufacturer ModeL Name was found")
                print("No Modality was found")

            # Calculate the relative path to maintain folder structure
            relative_path = os.path.relpath(root, src_dir)
            dest_folder = os.path.join(dest_dir, relative_path)

            # Create the destination folder if it doesn't exist
            if not os.path.exists(dest_folder):
                os.makedirs(dest_folder)

            # Copy the DICOM edited file to the destination folder
            dest_file = os.path.join(dest_folder, file)
            ds.save_as(dest_file)
            print(f"File {file} copied to {dest_folder}")


# Define the source and destination directories
src_directory = r"D:\11-02-25_Hirslanden_neu_DINA\PID6212"
dest_directory = r"D:\11-02-25_Hirslanden_neu_DINA\PID6212_edit"

# Call the function to copy DICOM files
change_pateint_name(src_directory, dest_directory)

