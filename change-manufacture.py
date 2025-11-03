import os
import pydicom
import warnings

# Suppress specific warnings from pydicom
warnings.filterwarnings("ignore")


def change_manufacture_name(src_dir, dest_dir):
    """Copy DICOM files from src_dir to dest_dir, maintaining folder structure."""
    for root, dirs, files in os.walk(src_dir):
        for file in files:
            file_path = os.path.join(root, file)

            # get the manufacture model name
            ds = pydicom.dcmread(file_path)

            try:
                # change the manufacturer model name from Tigress to MAMMOMAT B.brilliant
                ds['ManufacturerModelName'].value = "MAMMOMAT B.brilliant"
            except:
                print("No Manufacturer ModeL Name was found")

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
src_directory = r"E:\Work\Fälle Trennung\Tigress-to-Brilliant 20.12.24\Rest"
dest_directory = r"E:\Work\Fälle Trennung\Tigress-to-Brilliant 20.12.24\Rest-transfrom"

# Call the function to copy DICOM files
change_manufacture_name(src_directory, dest_directory)

