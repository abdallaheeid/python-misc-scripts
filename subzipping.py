# Write a program to zip each sub folder in a root folder and save it in a destination folder.

import os
import zipfile
import tqdm

def zip_folders(root_folder, destination_folder):
    for folder in tqdm.tqdm(os.listdir(root_folder)):
        with zipfile.ZipFile(os.path.join(destination_folder, folder + ".zip"), "w") as zipf:
            for file in tqdm.tqdm(os.listdir(os.path.join(root_folder, folder))):
                zipf.write(os.path.join(root_folder, folder, file), file)
                
zip_folders(r"E:\Work\Icad Daan\Part-2", r"E:\Work\Icad Daan\Zipped-2")