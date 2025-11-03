import os
import shutil


def copy_eight_files(src_folder, dst_folder):
    # Walk through the source folder
    for root, dirs, files in os.walk(src_folder):
        # Skip if the folder doesn't contain at least 8 files
        if len(files) < 8:
            print(f"Skipping folder {root} as it has less than 8 files.")
            continue

        # Create the corresponding subfolder in the destination folder
        relative_path = os.path.relpath(root, src_folder)
        dest_subfolder = os.path.join(dst_folder, relative_path)
        os.makedirs(dest_subfolder, exist_ok=True)

        # Copy the first 8 files from the current subfolder
        for i, file_name in enumerate(files[:8]):
            src_file = os.path.join(root, file_name)
            dst_file = os.path.join(dest_subfolder, file_name)
            shutil.copy2(src_file, dst_file)
            print(f"Copied: {src_file} to {dst_file}")


# Replace these paths with your source and destination folder paths
source_folder = r"D:\24-09_Völkl_ohne Befund\Dina-out"
destination_folder = r"D:\24-09_Völkl_ohne Befund\Dina-out-no-raw"

copy_eight_files(source_folder, destination_folder)
