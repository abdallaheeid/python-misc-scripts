import os
import shutil
import pydicom
import warnings
import pathlib

# Suppress specific warnings from pydicom
warnings.filterwarnings("ignore")


def copy_dicom_files(src_dir, dest_dir):
    """Copy DICOM files from src_dir to dest_dir, maintaining folder structure."""
    for root, dirs, files in os.walk(src_dir):
        for file in files:
            file_path = os.path.join(root, file)

            # get the file path sub subfolder name at level -3
            add_to_comment = pathlib.Path(file_path).parts[-3]
            print(add_to_comment)

            # Read the DICOM file
            ds = pydicom.dcmread(file_path)

            ds.PatientComments = add_to_comment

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
src_directory = "E:\Work\Inbox-Imports\TestBilder München\Original"
dest_directory = "E:\Work\Inbox-Imports\TestBilder München\Processed"

# Call the function to copy DICOM files
copy_dicom_files(src_directory, dest_directory)

